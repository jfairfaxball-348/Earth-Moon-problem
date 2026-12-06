# Exact low-independence tests around twelve cross-agent controls

The two archived pages of each root are fixed literally. An old edge may be removed, but not transferred to the other page. A newly inserted edge is an absent old contact, assigned to exactly one page. Each test allows **at most three old-edge deletions and at most twelve insertions**. Page embeddings can change arbitrarily.

The target at order 28 is no independent set of four vertices. Such a graph could not be nine-colourable, because nine classes of size at most three cover at most 27 vertices. At order 27 the test here additionally requires that a **specified** named vertex belong to no independent triple. Then nine classes also cannot cover the graph: all nine would have to have size three. This is sufficient but not necessary for non-nine-colourability. Even an order-27 graph without an independent four-set can fail a nine-colouring for a different reason. These exclusions therefore do **not** rule out all ten-chromatic graphs in these edit neighbourhoods.

| Old edges eligible for deletion | Verified scopes | Not covered |
| --- | --- | --- |
| Any old edge | Nine order-27 roots, with baseline independent-four counts 45, 56, 64, 66, 67, 67, 69, 76 and 90 | The order-27 root with count 32 and both order-28 roots (counts 151 and 164) did not resolve in this unrestricted run. |
| Only 28 ranked old edges, listed in each record | All twelve roots: ten at order 27 and two at order 28 | No extension to arbitrary deletions on the remaining three roots. |

For the restricted scopes, each old edge is scored by how many four-sets or anchored triples would become independent upon deleting that edge alone. A triple counts eight and a four-set counts one; take the 28 smallest scores, breaking ties by the ordered endpoints. The archived checker regenerates this pool. For the unrestricted scopes it uses every old edge.

The evidence consists of the labelled old pages, literals for nonplanar subgraphs, and the original edit budgets. The checker verifies the original colourings and the nonplanarity of **every** archived cut with NetworkX. It regenerates an ordinary CNF using independent old-edge deletion variables and totalizer bounds, asks a separate solver for a proof, and requires external DRAT verification. This checks the precise scoped exclusion rather than trusting the search solver's return code. All 21 masters passed; there were no candidate witnesses.

    python -m pip install networkx python-sat
    python check.py check ranked.json.gz --out /tmp/alpha-ranked --checker /path/to/drat-trim
    python check.py check unrestricted.json.gz --out /tmp/alpha-full --checker /path/to/drat-trim

The same twelve controls originate in the [literal donor study](../2026-12-06-cross-agent-alpha-experiments/README.md). The next unresolved test within these budgets is the unrestricted order-27 root with 32 independent four-sets, plus the two unrestricted order-28 roots.
