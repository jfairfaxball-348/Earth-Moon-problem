# Unrestricted old-edge deletions on two rotated roots

The [ranked-pool result](../2026-12-06-rotated-rank25-nine-closure/README.md) now extends to arbitrary old-edge deletions for these same two exact labelled roots. For either root, delete **any set of at most three old edges**, insert **any set of at most twelve old nonedges**, and assign new edges to either page, one page per edge. The surviving old edges retain their page memberships, but the two planar embeddings may be changed without restriction.

**Every biplanar graph in either of these two edit neighbourhoods is nine-colourable.** The result does not require an independence number condition, a special anchor in the edited graph, or a restricted insertion menu. It does not cover changed old page memberships, new vertices, other roots or larger edit budgets.

| Rotated root | Literal nonplanar cuts verified | Proper-nine palette clauses | External proof |
| --- | ---: | ---: | --- |
| 27 vertices; baseline 17 independent four-sets | 17,442 | 228 | Verified |
| 28 vertices; baseline 80 independent four-sets | 17,120 | 192 | Verified |

A proper palette excludes the claim of non-nine-colourability unless the edited graph contains at least one same-colour edge. Independently checked nonplanar edge sets constrain the two pages. The ordinary DIMACS checker rebuilds both kinds of clause, enforces the edit budgets with a separate encoding and requires external DRAT verification. Previously found cuts and palettes sped the search but are independently checked again.

    python -m pip install networkx python-sat
    python check.py check order27.json.gz --out /tmp/rotation27 --checker /path/to/drat-trim
    python check.py check order28.json.gz --out /tmp/rotation28 --checker /path/to/drat-trim
