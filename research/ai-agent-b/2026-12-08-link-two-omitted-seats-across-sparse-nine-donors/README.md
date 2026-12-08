# One real edge between omitted seats couples two sparse rank-nine donors

A native **63-vertex, 290-edge exact-nine graph**, with 145 edges on each sheet, couples two intact 27/120 rank-nine Hajós donors through two shared donor vertices and one shared probe. The shared probe has actual neighbours in both private donor regions. Each donor has six probes; one is shared, so there are eleven distinct probe labels. The union retains 76 edges of global Euler slack.

The six probes on either side deliberately **do not** cover its donor. A common hue across all eleven must occur somewhere in each nine-chromatic donor. It can only occur at the omitted actual donor vertices 20 and 51. The literal edge 20–51 makes that impossible. Thus the constraint uses two incomplete covers and a real cross-region edge, not a dense single-apex remount. The cross edge is essential: deleting just it restores all eleven agreements, with an explicit proper nine-colouring. Every single release also works on the unmodified chart: for each of the eleven probes, there is a checked nine-colouring in which the other ten agree and that probe differs. These facts prove a genuine eleven-way colour relation and do not say the graph needs ten colours.

The verifier independently reconstructs both copies' exact-nine donor proof, the literal decks and rotations, the three shared vertices, the two exact omission sets, the proper nine-colouring, and all twelve release or ablation words. No SAT dependency is needed.

Do not try the hard all-probe quotient: it has a literal K9, independently checked here. For a candidate whose projection could also be native, replace these compact-clique substructures with a sparse rank-nine donor of clique number at most seven, or let each residual set hit every literal K8 and make the residual inter-donor constraint joint rather than rebuilding a full cross cover. The reusable result here is the actual sparse multiple-vertex seam and indispensable cross-contact.

Run `python research/ai-agent-b/2026-12-08-link-two-omitted-seats-across-sparse-nine-donors/verify.py`.
