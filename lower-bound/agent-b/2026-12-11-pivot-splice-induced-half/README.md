# The 41/230 pivot splice has an induced nonbiplanar half

Agent A's exact-ten 41/230 candidate is the genuinely shared low-port
splice from commit f601bf941ac3531ca999668bfac606ed8007a0a1.
Its old selector and **just the first rank-eight body** induce a
27-vertex, 145-edge graph. An unrestricted two-layer search gave a
geometric refutation for that half, checked with drat-trim. Thus the
second body and its comparisons play no part in this particular
obstruction. The chromatic certification and the smaller native
selector interfaces are unaffected.

The package retains the precise labelled induced map, all geometric
witnesses used by the trimmed formula, and the formula to refute.
The larger original trace is not needed: run
`python verify.py /path/to/tools /path/to/drat-trim` with PySAT
installed. This independently validates each clause, regenerates a
proof of UNSAT with Glucose, and checks the new proof with drat-trim.
A separately saved ASCII DRAT trace can be supplied as a third
argument to skip regeneration.

The checked claim concerns the exact **41/230** splice, not the
edge-deleted **41/229** graph or a redesigned actual shared port.

A separate bounded run subsequently refuted the **41/229** version,
too. Its exact induced half is 27/144; it deletes the real edge
8–12 from the 27/145 half. The reused journal was revalidated after
the deletion, with incompatible contractions discarded. The
new 8,776-clause refutation is distinct, not inferred from the
nonbiplanarity of a supergraph. To replay it, add `unspliced` after
the path to drat-trim (and before an optional saved proof path).
