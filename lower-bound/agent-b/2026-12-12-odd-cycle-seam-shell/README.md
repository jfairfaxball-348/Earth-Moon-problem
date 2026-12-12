# Native odd-cycle seam gate

Four checked 30-vertex, 158-edge two-layer charts on a common hub with
two intact nine-chromatic (K_6\vee C_5) lobes. These have the same
two-match prohibition as the earlier 28/142 seam, but no private
six-clique: its replacement is the induced six-chromatic (K_3\vee C_5).
In each chart exactly the three patterns `00`, `01`, and `10` occur for
the two cross-lobe equality flags in ordinary nine-colourings.

The flags compare (x,y) and (g,h). If both hold, the anchor (a),
(x), and (g) have three distinct colours (they form an actual
triangle), and the actual guard (C) has a fourth. Every one of the
eight newly attached shell sites sees (a,C) and exactly one of each
pair. Thus the induced six-chromatic shell has only five colours
available, a contradiction. Removing one held edge in the actual
pentagon allows both flags and equality at the held endpoints; its word
is included alongside one word for every permitted full mode.

The old private K6 architecture made a literal K9 upon either single
pair identification. Here the comparison exposes a **K6 joined to a
pentagon**, not a literal K9, as its guaranteed core after either
single identification. The verifier checks that each entire singly folded graph still has clique number eight. This removes that specific
obstruction, not a proof that a folded whole chart is biplanar.
Folding both pairs creates a (K_7\vee C_5)
subgraph with 61 edges on 12 vertices, exceeding the biplanar Euler
bound 60, so that shortcut cannot produce a ten-colour witness.
The four actual graphs here admit nine colours. The useful direction
is now a different native comparison or weaker geometric interface
that changes the flags without literal double folding.

Replay: `python -S verify.py`. No search solver is needed to check
these finite certificates.
