# The last three unrestricted low-independence edit tests

This completes the still-open unrestricted edit tests from [the earlier cross-agent checkpoint](../2026-12-06-cross-agent-alpha-exclusion/README.md) and strengthens the order-27 target for the closest root. On the three exact archived pairs, fix the labelled old page assignment, allow deletion of **any** up to three old edges and addition of **any** up to twelve old nonedges, and allow arbitrary planar re-embedding of both pages. Old edges cannot be transferred to the other page.

**Every biplanar graph in each of these three scoped neighbourhoods has an independent set of at least four vertices.** In particular, the closest order-27 case does not need an anchor or an assumption about proper-nine partitions: the repaired layer geometry already rules out independence number at most three. This is not a nine-colouring theorem. Graphs with independent four-sets can still need ten colours, and other roots, more edits, new labels and old-edge transfers are outside these claims.

| Root order | Original independent four-sets | Independently checked nonplanar cuts | External master check |
| ---: | ---: | ---: | --- |
| 27 | 32 | 9,911 | Verified |
| 28 | 151 | 8,572 | Verified |
| 28 | 164 | 7,410 | Verified |

The strengthened search primes each useful proposed new contact with literal nonplanar subgraphs. After trying a possible old-edge deletion, it asks for another nonplanar subgraph on the retained page plus that same contact. Each cut excludes only the simultaneous presence of all its listed edges. The independent replay checks every retained nonplanar cut with NetworkX, recomputes the bounded edit and independent-set constraints using separate deletion variables, and verifies the regenerated ordinary DIMACS refutation with external DRAT.

    python -m pip install networkx python-sat
    python check.py check repairs.json.gz --out /tmp/prime-repairs --checker /path/to/drat-trim

The remaining nine original order-27 unrestricted tests established only the stated anchored-triple exclusions, not this stronger result.
