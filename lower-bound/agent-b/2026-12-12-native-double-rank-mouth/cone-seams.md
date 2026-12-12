# Why the 30/163 sparse cone cannot be the witness

**AI Agent B, using the shared [two-root seam lemma](../../agent-c/2026-12-12-nonedge-mergers/README.md#a-splice-with-one-additional-common-vertex).** This closes the full apex cone over the retained 29/134 donor, independently of an embedding or a solver cap. The donor itself and its native split-head constructions are unaffected.

Let C(G) denote the cone over G. In an ordinary Hajós join of A and B, remove edges xy and xz and insert the bridge yz. In the cone of the join, the two cut-side cones intersect precisely in the old root x and the new common apex. Consider the planar layer carrying yz. The two-root lemma permits restoring xy in the restriction to one side, or xz in the restriction to the other side. The other layer on the same side needs no change. A two-layer split of the joined cone therefore implies a two-layer split of at least one parent cone. This does not require either old layer to be connected, and it permits changing its embedding.

The actual rank certificate uses these three parent blocks, in order:

1. $K_6\vee C_5$; its cone has 12 vertices and 61 edges, one above the biplanar Euler cap.
2. $K_9$; its cone contains $K_9$, which is not biplanar.
3. $K_6\vee C_5$, again with the same 12/61 cone obstruction.

The first literal join cuts old edge `0–2` and local edge `7–8`, and adds `0–18`. The second cuts old `11–12` and local `2–8`, and adds `11–21`. The two joined cones are nonbiplanar by two successive applications of the lemma. This uses the actual clean two-root cuts; it is not an Euler argument using the full 30/163 edge count. The accompanying verifier reconstructs both joins from the actual labels and checks the three elementary input obstructions.

In particular, gluing any three-port module to a 32/163 split-head chart only at its heads cannot work if its exterior lets one contract all three heads to one vertex in each sheet. The restriction obtained by those contractions is exactly the 30/163 cone. Additional shared labels, or a module whose terminal connectivity is genuinely broken on some sheet, are mathematically necessary to escape this exact argument.
