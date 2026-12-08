# Route the probe colour without creating a nine-clique

**Correction:** The original exact 43/233 and 56/301 completions in the previous checkpoint are nonbiplanar, not open. Each contains a literal K9; the checker gives its exact labels. Their native prefixes and exact-ten proofs are unchanged. Do not spend more time trying to split those exact originals.

There is a constructive alternative. In a branch where a literal selector terminal matches the probe, a donor vertex need not see the probe itself: it suffices to see both possible matching terminals of that type. Replacing a blocked probe spoke with those two physical contacts removes the offending K9 while preserving the chromatic argument. The same search allows the actual split-receiver contact to choose either seam endpoint.

The resulting exact-ten **43/236** and **56/303** retain every edge of independently checked native **43/228** and **56/294** layers, respectively. They have no K9, pass separate induced Euler screens, and come with proper ten-words. The prefixes still admit nine colours. Eight and nine actual edges remain in the respective exact targets; the full splits are unverified.

Run `python check.py` for the older K9 certificates, new absence of K9, literal rotations, rank and conditional coverage proof, and proper colourings. Check density and K9 on every changed exact menu, not on the native prefix alone.
