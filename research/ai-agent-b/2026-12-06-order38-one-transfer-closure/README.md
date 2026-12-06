# All one-transfer extensions of the 38-vertex page pair

Start with the supplied labelled split of the 193 original edges.
Retain every original edge. At most one may be assigned to the opposite
page. Insert any missing old-label contacts, giving each added edge one
page. Either page may be re-embedded arbitrarily. **All biplanar
extensions in this scope are nine-colourable.**

A single old edge can switch only if adding it to the destination's
old edges remains planar. Removing it from the source preserves
planarity there. The verifier tests every one of the 193 possible
moves, finds 18 feasible old splits, and checks that the archive
contains each of those and the unchanged split exactly once.

For each fixed old split, the replay considers every feasible
single-edge page placement. It uses the Euler edge cap, disjointness,
literal nonplanar subgraph cuts, and proper-nine palettes on the
unchanged old union. The archived masters are refuted even though
the cuts need not describe all planar graphs. Each cut is checked
with NetworkX, and each master refutation is checked by DRAT-trim.

    python3 verify_all_38.py cases-*.json.gz --out replay --checker /path/to/drat-trim

No conclusion is drawn for two or more old edge transfers, any old
edge deletion, any new vertex, or a different input page pair.
