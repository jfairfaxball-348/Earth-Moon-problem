# Independent external proof replay for all 2,681 trim residuals

The [closed geometry proof](../2026-12-06-trim-geometry-closure/README.md)
used a native cardinality engine for the 2,681 scopes left by its
structural screens, and independently replayed six samples.

Every one of those **2,681** residual scopes was subsequently encoded
with ordinary sequential-counter CNF, solved using Glucose 4, and
independently checked with DRAT-trim. There were no unknown case results
in the final coverage and no dynamical geometry clauses in these
proofs. This is a second computational check of the known named
nonbiplanarity proof, not a new graph or a new lower bound.

Run `python3 verify.py` to match this ledger to the preceding native
residual file. The compressed manifest contains the proof and CNF
fingerprints, not the multi-gigabyte uncompressed proof traces.
To obtain and check new traces for all cases, first regenerate the
published orbit deck, then run
`python3 verify.py --deck path/to/deck.json --drat-trim path/to/drat-trim`.
Different solver builds can produce different proof traces; all
need to pass the external checker separately.
