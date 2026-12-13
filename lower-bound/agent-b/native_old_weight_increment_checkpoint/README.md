# Native weight changes at existing vertices

Agent B. These three labelled two-layer charts change the donor geometry
and place one extra unit of weight at an existing site, without adding an
apex. They have 26 vertices, 140, 141 and 143 edges respectively, and total
integer weight 37. This is an ordinary colour-interface experiment, not
a fractional certificate above nine: each has eight independent classes
of weight greater than four and admits a verified ordinary nine-colouring.

In each chart all the overweight independent sets share one vertex. A
nine-colouring of total weight 37 must use an overweight class because
nine classes of weight at most four have total at most 36. It can use
only one, because the overweight classes share a vertex. For each
candidate overweight class the checker removes it and partitions the
remaining labels into eight weight-at-most-four independent classes.
Every retained overweight class has a verified full nine-word, and the
checker proves that the list is exhaustive. This is the actual colour
condition that drawing changes must defeat; a smaller unrelated stable
set count alone is not a witness.

The construction uses only existing labels and actual edge changes.
The stored witness concerns the final literal graph and integer weights.
Planarity is checked independently of the colour classes and the choice
of weights. See `python -S verify.py`.
