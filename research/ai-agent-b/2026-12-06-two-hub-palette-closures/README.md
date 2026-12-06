# Exact two-hub support-space refutations

Both templates are excluded on roots 00, 01, 06, 07, 08, and 09. The separate template is additionally excluded on root 04. The evidence ledger lists all thirteen labelled scopes. A template adds two vertices to an induced old root, either with an edge between them (linked) or without one (separate). There is no restriction on how any old edge may be assigned to the two planar pages. No edges between old vertices may be added.

Each support-space formula starts with necessary conditions for a ten-colour biplanar graph in that scope:

- The [two-hub support lemma and singleton palettes](../2026-12-06-two-hub-critical-supports/README.md) force the degree floors, forbid a universal new vertex, require coverage in the separate case, and require nesting for small linked supports. The old cut rules out saturation.
- Each of the two old cut sides enlarged by both new vertices obeys the Euler edge bound. No page assignment is fixed by this.
- A single support containing an old K8, or linked supports sharing an old K7, form a literal K9. The [planar-complement theorem](https://doi.org/10.1090/S0002-9904-1962-10850-7) excludes biplanar K9.
- The linked case need only consider unequal supports by the [closed identical-support family](../2026-12-06-identical-two-hub-obstruction/README.md). Swapping the new labels permits a lexicographic order on their two support bitstrings.

For each recorded proper old nine-colouring, append the clauses that every allowed assignment of colours to the two new vertices must be blocked by a selected old neighbour of a corresponding colour. Thus any hypothetical non-nine-colourable extension obeys every recorded palette clause.

Each included ordinary CNF was externally refuted. These scopes ended by palette exhaustion, without any omitted colour probes or provisional geometry cases. The portable checker verifies all old palettes and graph data, rebuilds each formula, and independently generates and checks a DRAT refutation.

Run with Python 3, NetworkX, python-sat and an external drat-trim executable:

    python verify.py --drat-trim /path/to/drat-trim

The refutations apply only to the positive scope list in the ledger; other roots, old-edge changes or more than two new vertices remain separate questions.
