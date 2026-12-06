# Exactly three old contacts on every left K8 row preserve different terminals

Take the old 19-label, 95-edge left piece and add eight vertices inducing a clique, each with exactly three old neighbours. If the augmented graph is biplanar, a nine-colouring exists in which terminals 7 and 8 are different. This handles a case not covered by the [heavy-contact or two-light-row proof](../2026-12-06-left-k8-heavy-palette/README.md).

For each of 132 literal proper terminal-different old palettes, assign the new clique distinct colours from its available lists. Only Hall subsets of size seven or eight can fail: each row sees at most three colours, whereas a subset of size $d$ violates Hall only if all its rows see at least $10-d$ colours in common. The formula chooses 24 old contacts with exactly three per row. It forbids every literal K9, imposes harmless lexicographic sorting on the new contact rows, and asks each old palette to fail one of those two Hall conditions. In a full eight-row failure a common colour cannot be a singleton old class, since that would join that old vertex to the K8 and form K9.

The formula is UNSAT with an independently checked 100,662-clause DRAT replay. Nothing about a displayed old page assignment is used. Other no-heavy profiles with zero or one row of size two are not covered by this particular proof.

    python check.py /path/to/drat-trim

Requires python-sat.
