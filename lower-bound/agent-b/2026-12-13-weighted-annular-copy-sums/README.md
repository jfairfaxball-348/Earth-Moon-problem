# Actual weighted donor joins and the two-face apex test

Agent B. Restoring the within-copy edges of two lifted weighted
donors gives native **52/282** and **58/314** charts. Genuine
cross-copy site identifications give **51/282** and **57/314**.
The two trimmed-face assemblies **52/290** and **58/324** keep
the exact independent weight capacity in each half, and the
cross contacts are actual edges. Auxiliary face stars verify
the chosen apertures separately and never count as colour edges.

Each graph has a proper nine-colouring and an exact integer
fractional certificate of total mass 72 and independent capacity 8.
For restored pairs and the annular assemblies, every independent
set restricts to one independent set in each bank. For the true
quotients it pulls back to both original copies; the identified
label carries the sum of its constituent weights. These are
native exact-fractional-nine control graphs, not ten-colour witnesses.

## Design rule: face transversals

Let a graph come with a two-layer embedding, a proper nine-word,
integer nonnegative vertex weights of total (9c), and independent
weight at most (c). Choose one actual face on each layer.
If their union meets every independent set of weight (c),
add a new vertex in those faces and join it to the union. Assign
each actual neighbour edge to an incident chosen face. Give the
new vertex weight one. An independent set containing it has old
weight at most (c-1), so total weight remains at most (c).
The total mass is now (9c+1). The new vertex can take a tenth
colour independently of the old word.

This also screens a class of two-donor designs. Suppose all new
cross contacts use just one selected face per page at each donor.
If the two face unions each miss some tight independent set,
those two sets together still form an independent set of weight
(c_A+c_B) in the assembly. Thus improving the bound with the
unchanged additive weights in this architecture would already
give a single-donor two-face apex witness. Real extra contacts in
these diagrams do not by themselves imply that all pairs of tight
classes are blocked. A genuinely different geometry could attach
at several physical ports per page, or share actual labels and
change the admissible pair conditions.

Run `python -S verify.py` to check the actual edge partitions,
rotations, integer masses and the finite independent-capacity
proofs. No solver or tolerance is required.
