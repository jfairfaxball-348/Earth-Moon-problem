# Two disjoint complete five-port fills on the order-21 root

Choose any two disjoint five-sets of the supplied labelled root,
complete each to a clique, and retain all original edges. Every
resulting graph that is biplanar has a proper nine-colouring.

The independent replay selects literal marked sets, enforces the
whole completed edge set and the necessary biplanar Euler edge cap,
then asks for an augmentation not excluded by the archived proper
nine-colour palettes or the literal K9 obstructions. A palette blocks
only completions that it properly colours; a literal K9 blocks only
completions containing all its edges. K9 is not biplanar by the
[planar-complement theorem](https://doi.org/10.1090/S0002-9904-1962-10850-7).
The resulting master has 2,135 variables and 4,841 clauses, and its
refutation was independently checked by DRAT-trim.

    python3 replay.py root21.json full21.json --out proof --checker /path/to/drat-trim

This is a simultaneous two-window scope; neither window is assumed to
be a face in the original drawing, and the proof does not fix a
re-embedding. It does not automatically cover partial fills, old-edge
deletions, new vertices, or different roots.
