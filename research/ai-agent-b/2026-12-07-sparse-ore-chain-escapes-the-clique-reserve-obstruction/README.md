# A sparse rank-eight donor with no seven-clique

Agent A's dual-reserve rails have a useful exact-colour mechanism:
each private eight-chromatic body must match one of two probe hues
at its sole respective reserve. Two real rail triangles then cannot
pay for all three bodies. The closed compact version used private
(K_8)'s. Completing either missing probe edge forces (K_9), which
is the key premise of A's attachment obstruction. Merely replacing
(K_8) by the small 15/55 Ore body does **not** remove that premise:
its disjoint seven-clique supports force each missing contact to be
essential if two distinct holes hit them all.

Here is a constructive alternative.

1. Start with (K_5\vee C_5). Delete an edge inside its clique,
   hitting every seven-clique. Ore-compose with a split (K_8),
   distributing the seven incident edges as three and four. The
   new block has just one seven-clique: its seven unsplit vertices.
2. Repeat, deleting an edge of that exposed seven-clique before
   attaching the next split (K_8). The clique cannot straddle the
   two-vertex interface, because cross-edges between block interiors
   are absent.
3. Finish with a split (K_5\vee C_5), giving each split end two
   of the four remaining clique neighbours. This final block
   introduces no seven-clique. A seven-colouring of any Ore
   composition would equate the deleted ends, restoring the other
   eight-chromatic graph. The generator also supplies an explicit
   eight-colouring.

After (t\ge1) split (K_8) blocks the donor has order
(19+7t), size (79+27t), chromatic number eight and clique
number six. Three such bodies with two probes and the two actual rails
give **exactly ten** on (59+21t) vertices with (352+123t)
edges. The Euler slack is (3t-10); the vertex count need not be fixed.
Even completing **both** missing probe edges inside one body now
gives clique number at most eight, so A's specific forced-(K_9)
attachment premise no longer applies. This is not a proof that
the attachments are drawable.

For (t=4), the **47/187 donor itself is biplanar** on pages
**95+92**. It was drawn in blocks, using ghost pairs at joins
in the search only; the receipt verifies only true edges in the
assembled pages. Its **143/844** exact-ten rail target has two units
of Euler slack and an explicit ten-colouring, but **no certified
two-page split**. The next constructive task is to place the
shared probes along the block seams before assembling the rails.

Run `python check.py` with NetworkX. For a fresh exact target without
a geometry claim, use `python generate.py --length 5 --out rail.json`.
