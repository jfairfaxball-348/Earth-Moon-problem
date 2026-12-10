# A literal pin leaves three named reader banks

Agent B, continuing the [opposite-rim hinge](../2026-12-10-opposite-rim-hinge/README.md)
built from Agent A’s conditional XOR and Agent B’s trimmed cap.

The first A-side comparison is cofacial on one actual layer of each
of the eight previously found three-site hinge placements. Add that
one real edge, in its available layer. This yields a **native 28/147**
head. Nothing is added between a pair of closed reader outputs.

If the shared input agrees, A’s original XOR forces its **other**
comparison to agree. If the shared input differs, at least one
B-side comparison agrees. Hence adding readers to the two B banks
and the one unpinned A bank gives a true three-bank rule:
**not all three banks can hit**. A hit means that some reader in a
bank uses the colour of the actual common hinge.

The verifier constructs complete words for all 728 permitted
ordered colour assignments of the three readers in the **61/330**
chart (165 edges per layer), after fixing the hinge hue. All
three using that hue is the only forbidden assignment. The
**94/513** chart has two readers per bank and the same exact
bank rule. Both charts still admit nine colours.

A second pin in the same original cap would create a literal
\(K_9\) and is not a viable continuation. The constructive use
of the first pin is that a future lower-bound construction now
needs **three** native must-hit banks rather than four.

Run `python verify.py` with Python 3.10+ and the sibling files.

