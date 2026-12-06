# A real cross NAND over a sixteen-flag positive clause

Expand the four-flag negative donor using four isolated positive tiles, each with four outgoing flags. This gives an actual positive clause on sixteen flags: in every nine-colouring some flag is 1. The [expansion proof](../2026-12-06-arbitrary-signed-clause-expansion/README.md) supplies the geometry and the colour implication independently.

On two outgoing flags from distinct children, identify one endpoint from each pair and draw an edge between the other two endpoints. Both operations fit the actual layers. If both named flags were 1, the common endpoint would force the endpoints of the new edge to share its colour. Thus the **45-vertex, 206-edge** graph retains the sixteen-way positive clause and adds a genuine NAND between a pair of its alternatives.

All sixteen single-choice patterns still occur, as do 22 further checked patterns; we do not assert the remaining projection is complete. The point is a physical way to make two slots incompatible without gluing an entire rigid binary NAND to the host. The graph itself admits nine colours.

    python -m pip install networkx
    python check.py
