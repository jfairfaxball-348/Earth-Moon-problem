# Profile of the ten-colour candidate corpus

*17 December 2026. Data behind §3 of [lower-bound/PROOF_MAP.md](../../../lower-bound/PROOF_MAP.md).*

[profile.jsonl](profile.jsonl) has one row for each of the 1,459 graphs in the solver queue. Each row records:
- the id and labelled hash, matching the [verdict ledger](../solver-verdicts/verdicts.jsonl);
- order, size, and Euler deficit 6n − 12 − m;
- clique number and number of maximal K₈s;
- minimum degree and verdict;
- size and clique number of the refutation core, where the ledger gives one;
- for 656 graphs, the exact fractional chromatic number and independence number. These are every graph with at most 34 vertices and 42 larger ones.

To print the figures quoted in the map:

```
python validation/lower-bound/corpus-profile/summarize.py
```

`profile.py` regenerated the table from the local queue in `artifacts/tmp/earth-moon-queue`, which is not in git, and from fractional values computed with [tools/fractional_chromatic.py](../../../tools/fractional_chromatic.py). That tool gives exact rational certificates for both bounds. The verdict column is the ledger's: UNKNOWN rows closed by a repository proof appear as `UNKNOWN-closed`. Clique numbers and fractional values are not lower-bound evidence of any kind.
