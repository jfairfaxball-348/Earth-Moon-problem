# Adjacent two-label growth on all cooperative six-switches

For each of the 21 assignments in the [cooperative six-transfer star atlas](../2026-12-06-cooperative-six-star-domains/README.md), keep all 193 old edges in the indicated pages. Either page may re-embed. Any biplanar extension by two adjacent new labels is nine-colourable, whichever page contains their edge.

If either new label has degree at most eight, colour the remainder using the single-star theorem and insert it. Otherwise both new labels have at least eight old contacts. On the page carrying their edge, contracting that edge yields a single covered cofacial support. On the other page the two individual supports must each be covered. A failed old palette has a new vertex with no available colour or both new lists contained in the same singleton. The finite master forbids extending every recorded old palette simultaneously and uses literal nonplanar page cuts.

A shared triple of contacts is forbidden when a disjoint connected old component meets all three: contraction gives a K3,3 minor. The checker recomputes these static constraints, verifies each dynamic cut as a literal nonplanar graph, and regenerates an external DRAT replay. All 42 split/page scopes passed. Larger matching components, several simultaneous pairs, and other six-switch assignments are outside this result.

    tar -xzf receipts.tar.gz
    python check.py ../2026-12-06-cooperative-six-star-domains/cover.json.gz ../2026-12-06-cooperative-six-star-domains/universal.json /path/to/drat-trim --out patterns --verify
