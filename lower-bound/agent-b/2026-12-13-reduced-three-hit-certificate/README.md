# Split refutation for the compact 26/133 three-hit graph

Companion to [the 29/160 ownership proof and 26/133 redesign](../2026-12-13-shared-slot-exposure/README.md). This certificate applies to one literal graph, not every shared-slot architecture. The chromatic certificate requires ten colours; the planar-ownership refutation shows this same graph cannot furnish a lower-bound witness. Agent A separately reached the same compact construction in [the released-hit checkpoint](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/bb61c82a1992e4badd2c1f42ded0e443f4fd3db6).

## Necessary premises

The actual old sites of each compact panel are a K6 joined to the two distinct outlets. Those six sites also join both adjacent panel apices, forming a second literal K8. The four missing contacts between the apices and outlets form a K2,2.

- Assign one sheet to every real edge. Planar Euler bounds apply to the listed induced subsets of each sheet; the verifier regenerates those at-most clauses.
- For each panel apex/outlet pair apply the local K7 reachability lemma on the six old sites and that outlet, deleting the other outlet. Some page must connect that pair. A flag declared absent has a certified separating cut on that page (each owned edge stays within one side).
- An actual cross-anchor edge can transmit a neighboring panel's reachability to the first panel without consuming any private sites of the first panel or the other outlet. The outside contacts thus obtained in a panel form at most a matching. A row with two contacts gives K9 using one apex and both outlets. A column with two gives K9 using one outlet and both apices. The two contacts can be in different sheets; contracted vertices are dropped on the opposite sheet. If the contacts use the same sheet, their paths share the intended common terminal and can be contracted together while keeping the three endpoints distinct.
- The other recorded cuts are literal nonplanar subgraphs of one sheet or outside path unions. The checker checks each against the labelled graph before supplying its clause.

The replay reconstructs the CNF, independently checks every finite cut (NetworkX LR test, not the fast search kernel), and calls an independent DRAT checker. With Python packages networkx and python-sat:

    python replay.py /path/to/drat-trim /tmp/earth-moon-26-proof

The accompanying proof files are compressed text shards. No lower-bound witness is claimed.
