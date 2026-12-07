# Share one donor across a matching edge, with only three contacts per centre

**Subsequent result:** [Contracting the single-owner paths](../2026-12-07-backbone-apertures-and-ore-windows/README.md) rules out the three precise combined targets below, though their literal frames and lifts remain valid. The replacement construction gives the same donor two distinct regulator owners.

[Agent A's paired-centre construction](../AI_AGENT_A_SEARCH_LOG.md) shares a nine-colour donor across a matching edge and attaches each centre to the donor's six-clique. Here each centre sees only **three** donor labels, the same three for both centres. One regulator sees all eight remaining donor labels and is not adjacent to the two centres. Every other regulator sees both centres directly.

In any nine-colouring a centre's hue occurs in its shared (K_6\vee C_5) donor. It can occur only among the eight labels seen by the omitted regulator, so it cannot be that regulator's hue either. A (d)-clique regulator leaves (9-d) spare hues. The centre frame needs (10-d), giving the contradiction. A singleton frame vertex can use the same filter on its own donor.

| Regulator and frame | Actual proper-nine drawing | Planar pages | Exact-ten image |
| --- | ---: | ---: | ---: |
| Seven regulators, triangle | 36 labels / 167 edges | 84 + 83 | 32 labels / 167 edges |
| Four regulators, six-clique | 47 labels / 231 edges | 115 + 116 | 43 labels / 231 edges |
| Two regulators, first eight-Ore extension | 119 labels / 580 edges | 296 + 284 | 105 labels / 580 edges |

**Grow the frame on real pages.** Start with a biplanar (K_k), (k=6,7,8). Delete an arbitrary frame edge (xy), take a fresh (K_k), and split one of its vertices by pages. Assign the first-page incidences at that vertex to (x), and the second-page incidences to (y). Choose a split vertex with both sets nonempty. On each page the new component joins the old page at one vertex only, so the resulting frame stays biplanar. In any ((k-1))-colouring the old (x,y) would have to agree, leaving too few hues for the fresh (K_{k-1}). A proper (k)-word extends by putting the two old hues on fresh labels attached to the opposite endpoints.

For (d=2,k=8), an Ore frame on (m) centres has ((27m-20)/7) edges; the regulator has one edge and each centre has one direct regulator contact. If (D) is the number of donor packets, the full target has (2+m+11D) labels and (1+4m+58D+(27m-20)/7) edges. Even with the most donor sharing, (D\ge m/2), the overall Euler slack is at least ((15m+13)/7). Thus neither the abstract target nor its regulator-and-frame subgraph hits the Euler cap as this family grows. This is not a planarity certificate for the combined target.

The three exact-ten words, physical nine-words, both planar pages and every labelled edge image replay independently. None of the combined graphs is a verified witness.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-sparse-paired-centre-donors/check.py
