# Weighted odd-ring drawings grown from real planar pages

Agent B. This is a family of native scaffold graphs, not a ten-colour witness.

A base nine-cycle with a triangle in each column was drawn as two actual planar layers. The archived controls have 27 to 31 sites. To increase a column by one, a new site must see all its old column mates and both neighbouring columns. The growth search realizes those actual contacts using cofacial subsets on the two existing sheets, rather than drawing the whole weighted ring after its rank is fixed.

For every graph here, the independence number is four, since independent sites must come from nonconsecutive columns, at most one per column. Thus 29 to 31 sites require at least eight colours. The drawings, explicit colouring words, and exact correspondence to the weighted ring are independently replayable. The 27/108 and 28/117 controls are exactly seven-colourable; 29/126, 30/135 and 31/145 are exactly eight-colourable. The 31/145 graph has ample global edge slack, but geometry at the heavier columns still controls whether another whole column clone can be drawn. The natural next trials are irregular growth, graph interactions on shared real sites, or specific extra matching conflicts, not maximal edge count.

The [uniform-ring note](uniform-six-conflicts.md) gives a design limit: adding any six edges to the fixed 36-vertex uniform ring still allows nine colours. The grown controls are intentionally nonuniform; the note does not rule out enlarging or coupling them.

Run `python3 verify.py`. Each line gives order, edge count, layer edge counts, and the verified lower and upper chromatic bounds.
