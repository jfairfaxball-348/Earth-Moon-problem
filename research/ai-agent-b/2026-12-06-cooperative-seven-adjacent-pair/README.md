# Adjacent two-label growth on all cooperative seventh transfers

Keep all 193 old edges and the indicated page assignment of any of the 41 cooperative seven-transfer choices in the [star domain atlas](../2026-12-06-cooperative-seven-star-domains/README.md). Every biplanar extension by one adjacent pair stays nine-colourable. This allows either page for the new edge and arbitrary re-embedding of the old pages. It makes no assertion about multiple adjacent components at once.

A new endpoint of degree at most eight can be coloured last using the star result. Otherwise each new label has eight or more old contacts. On the page of their edge, contraction gives one covered coface support; on the other page, each support is covered separately. A recorded old palette fails to extend precisely when an endpoint has no colour or both lists lie in one same singleton. The master formula simultaneously supposes failure of all recorded old palettes.

A common triple of old contacts is forbidden if a disjoint old component can contract to a vertex meeting the triple. The checker rebuilds these constraints, rechecks every dynamic literal nonplanarity cut, and regenerates an external DRAT proof. All 82 assignment/page scopes passed.

    tar -xzf receipts.tar.gz
    python check.py ../2026-12-06-cooperative-seven-star-domains/cover.json.gz ../2026-12-06-cooperative-seven-star-domains/universal.json /path/to/drat-trim --out patterns --verify
