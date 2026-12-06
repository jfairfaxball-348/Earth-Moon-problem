# Nineteen cross contacts reach the full rim

The [separate-bank construction](../2026-12-06-constructive-isolated-bank-relays/README.md) reaches all five rim labels even when the cross contact count rises to **19**. The included actual graph has 22 labels, 119 edges, 21 labels in its 9-core, and a proper nine-colouring. Both original compact donors remain intact. This is beyond the earlier elementary 15-cross-edge colour-matching guarantee, and one edge below the total two-page Euler capacity.

The replay reconstructs the two fixed donors inside the graph, checks the three socket faces, verifies both pages, and checks the literal palette. Run `python check.py` with networkx and python-sat. The relay still does not force ten; build indirect colour restrictions on the exposed labels rather than treating high contact count as a witness.
