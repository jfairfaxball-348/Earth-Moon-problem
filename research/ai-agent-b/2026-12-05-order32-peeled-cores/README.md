# Peel 38-vertex capacity leads to 32-vertex cores

Eight explicit 38-vertex marked-capacity graphs become 32-vertex
graphs after six valid degree-at-most-eight removals. Each removed
vertex can be reinserted into a proper nine-colouring using a colour
absent from its at most eight retained neighbours. This transformation
preserves the yes/no nine-colourability question, and an upper bound of
ten is also preserved by restricting the supplied proper colouring.

Separately, every core has independence bound four, with three adjacent
marked vertices whose class sizes are capped at 2, 2 and 3. Nine
colours therefore cover at most 31 vertices. The verifier independently
checks these bounds, the parent-to-core map and all neighbour lists.

Geometry does not transfer from a nonbiplanar supergraph down to a
subgraph. Independent one-fill exclusions in this checkpoint: **cores 0 (67 orbit scopes), 6 (105 orbit scopes)**. Other entries in this archive are
chromatic and reduction certificates only; no positive biplanar
witness is reported. The prior [32-vertex evidence](../2026-12-05-n32-marked-capacity/README.md)
and [further catalogue](../2026-12-05-marked-exchange-geometry/README.md)
are separate exact records.

With NetworkX and python-sat installed, run `python3 verify.py` to
check peeling, colour capacity and any deposited one-fill orbit maps.
Run `python3 verify.py --geometry` to independently solve all scopes
of the newly closed one-fill graphs. The audit records 4
external ordinary-CNF proof spot checks. A timeout is not an exclusion.
