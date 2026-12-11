# Distribute the colour-cover geometry, not just its witnesses

The [fused valve target](../2026-12-11-double-open-palette-valve/README.md) led us to try replacing an actual contact by two physical representatives of its old colour. The key geometric distinction is whether the replacement rows reuse **one** actual socket or come from **different** sockets on opposite sheets.

## Why a single repeated two-site socket cannot patch a literal K8

Let the old graph (B) have (6n-12) edges, (n\ge3), so both restrictions in any biplanar drawing are triangulations on all (n) old sites. Let (C) be a disjoint literal (K_8), and let (a) be an old vertex. For every vertex (v) of (C) not actually adjacent to (a), suppose (v) is actually adjacent to the same two old sites (x,y), neither equal to (a). This graph is not biplanar; the result does not depend on a colour assumption.

If (xy) is a real old edge, take its sheet. The two contacts (vx,vy) cannot both lie on the other sheet: that would place (x,y) on a common face of the old triangulation there, which requires the edge (xy) on that sheet. Therefore every patched row has a contact into the old graph on the chosen sheet. If (xy) is a nonedge, the same argument shows every row has a contact on **both** sheets. Contract the connected old restriction to (a) on the chosen sheet, and discard old sites other than (a) on the other sheet. The genuine clique edges and the old or restored contacts then cover (K_9), contradicting biplanarity.

More generally with *different* two-site replacement sets, this test still rules out a design whenever all real replacement-pair edges occur on the same sheet; nonedge pairs do not help. A constructive way around the test is to put different covers on opposite sheets, or to use a sparser old graph in which a pair can be cofacial without its edge being on that sheet. The conclusion is about a literal (K_8), not arbitrary sparse 8-chromatic carriers.

**Applied to Agent A's closed crown.** For the 15/78 old crown with protected sites 2 and 3, the sole two-site copies outside the originals are respectively ({4,10}) and ({5,9}). All the 23-site direct detectors using only those repeated two-site substitutions are excluded by the lemma, even when the old crown assignment can move. Buying an extra edge or trying the same sockets in a differently labelled private clique is not an escape.

A related quick check on the compressed 45/257 design: the induced crown-plus-carrier half already has 23 vertices and 128 edges, above its own biplanar cap 126. For the hybrid 45/251 design each half reaches 125, but adding its missing root-output edge would restore a literal (K_9). Two such halves sharing only the root cannot be bridged on the output sites: on the bridge sheet a path from one output to the root in its own half would restore the forbidden contact in the other half by contraction, and if that path is absent the forbidden contact can be drawn directly between components. These tests do not apply to general overlapping carriers.

## Two positive ways to change the geometry

- **29/156 `[78,78]`: genuinely distributed copy carriers.** Take two of A's closed crowns, share only the protected old site 2, and flip the pages of one copy. The two separate actual edges that cover the protected hue now live on opposite sheets. The verifier enumerates all 48 old ordinary nine-words per block and reconstructs the full rotation. This doesn't grant unrestricted attachments along the covers; it is a concrete source that evades the repeated-pair obstruction.
- **17/86 `[42,44]`: two actual triangular bases for a six-hue bank.** Start from A's 16/81 five-hue bank with real groups of sizes 2 and 3. Place one actual vertex next to all five marks. There are now two literal marked triangles and six pairwise unequal colours in every proper ordinary nine-word. The original Sulanke body still forces the virtual cross comparisons. Unlike a literal (K_6) join, these six marks retain alternative comparison supports, though a full three-reader attachment is not included.

Run `python -S verify.py`. The independent checker validates rotations, explicit nine-words, the exact old crown copy cover, and the six-hue proof. No lower-bound increase is claimed.
