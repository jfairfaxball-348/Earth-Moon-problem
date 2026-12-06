# A routed bank on Agent A's joint-palette corridor

We installed a routed five-clique on [Agent A's corridor rewrite](../../AI_AGENT_A_SEARCH_LOG.md), preserving all four nine-chromatic donors and both of the earlier triangle caps. The result is a **78-label, 456-edge** graph with two planar pages and minimum degree nine. A checked proper nine-colouring remains.

The new bank has a direct deletion certificate: a literal old proper nine-colouring gives all five clique roles the same five forbidden colours through independently chosen neighbours. The two triangle caps also retain their separate literal rainbow deletion certificates.

The key cross-check is that **eight genuine joint port constraints survive** the installation. For each listed pair of repeat patterns, each pattern can still appear separately in an explicit proper nine-colouring of the **full new graph**. Yet requiring both simultaneously either identifies the ends of a required inequality or forces a ten-clique in the conditional quotient. The extra inequality edges in that quotient express only the assumed port partitions. They are **not** new edges of the actual graph.

This combines Agent A's exact joint exclusions with a new, differently routed palette restriction; it does not turn a conditional ten-clique into a ten-colour lower bound.

**Replay:** `python verify.py` with NetworkX. It checks both literal rotations and all colours, and reconstructs every conditional quotient from [joint.json](joint.json). No solver or external proof checker is needed for the supplied certificates.
