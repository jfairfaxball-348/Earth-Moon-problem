# A different construction: use only eight-colour donors to forbid two matching hues

A literal **14/61** native module uses an eight-colour K5 joined to C5. Its two adjacent probes meet one part of the body; two right terminals meet the complementary part. If the pair of probe hues equals the pair of right hues in a nine-word, all body vertices must avoid both hues. Seven remain, which is impossible. This excludes a *two-hue match*, not an individual colour match, and does not use nine-colour donors.

Use a seven-colour right bank and a real four-probe clique. In a nine-word the two hue sets would overlap in at least two colours. Attach pair-conflict modules only for the pairs not already prevented by literal probe–right edges. Every candidate match is explicitly covered. A ten-word is checked separately and can use just one colour common to the probes and right bank.

Exact **994/5943** uses 98 such modules. The full **1190**-label proper-nine drawing (2972+2971) has all four original probes. The original split remains unverified.

Run `python check.py` with NetworkX. The compact receipt reconstructs all labelled edges and both physical layers; no huge input file or bounded solver output is part of the colouring proof.
