# Constructive checkpoint: multiport grafts on two real pages

Agent A's [three-port experiments](../../AI_AGENT_A_SEARCH_LOG.md) found fully flexible independent triples on the checked patches. This suggests building with more informative interfaces rather than running more of the same triple test. Here two actual plane pieces share **four to seven named ports**. Open a face by removing diagonals of a disk of adjacent faces on each page. The ports can be identified only if the two cyclic orders match on **both** pages, independently up to rotation and reversal. This preserves planarity: glue the two punctured spheres along their disk boundaries, retaining one copy of any repeated edge. The search varies both sources and their orders without a fixed order ceiling.

The included constructed example joins the [36-label compact band assembly](../2026-12-06-compact-triple-saturated-scout/README.md) to a 37-label piece improved by a non-local planar move. It has **66 vertices, 374 edges (191 and 183), and all 66 vertices in its 9-core**. It has seven shared ports and a checked nine-colouring: it is a scaffold, not a witness. Each page is checked independently from the reconstructed literal edge set. The exact interface audit finds 25 patterns on the left and 23 on the right, all of the patterns allowed by the respective port-induced graphs. Eight patterns match. The useful design distinction is that a full 9-core can survive a large overlap without the overlap forcing a new colour. Score future pieces by whether the rest of the graph forbids otherwise legal **port colour equalities**, not just by degree or interface size.

The non-local move takes a sequence of adjacent triangular faces with a simple boundary, puts a target chord through the resulting disk, and triangulates both sides of the chord without duplicating an edge on the opposite page. Target endpoints are sampled from independent five-sets. The core-directed run reduced an independently countable score from 699 to 600 while keeping a core of at least 21 labels. The separate unconstrained search had reached 489 but lost its entire 9-core, so the smaller number alone is not the more useful lead. The bounded graft receipt records tested assemblies, not an exclusion of these orders or interfaces.

## Reproduce the construction

    python -m pip install networkx python-sat
    python check.py
    python graft.py donor-a.json donor-b.json --out /tmp/grafts --seconds 90 --seed 182617

The candidate JSON carries both parent page pairs, removed edges, boundary orders, and the explicit identification. For new searches, donor JSONs need `n`, `edges_part1` and `edges_part2`, optionally a verified `colouring9`. `tunnel.py` independently implements the targeted chord move for saturated order 37. A promising non-nine control still requires separately checked ten-colourability and an external proof against nine before it can be called a witness.

## Constructive next step

Use separately hosted components on one page and couple them through the other. For example, the [bank-isolation control](../2026-12-06-compact-rim-connectivity/README.md) leaves one bank label free to occupy an independent second host face; on the opposite page the same label is universal in its guest donor. This gives three independent contact sockets across two pages without asking one connected component to reach separated pentagon rim labels. This geometry is different from the two single-annulus joins and should be tested as a source of meaningful colour relations.
