# One actual frame for four palette pairs, and a distributed pair gate

## Four pairs really can share one K6

The 10/41 capacity block in the [mixed A/B comparison](../2026-12-10-remote-pair-hall-mix/) is exactly K6 joined to two independent edges. In nine colours the two real pairs use colours from the same three-name set, so their palettes intersect. In eight colours they use the same two names. This is a global shared-body relation, not a separately copied authority at each edge.

There are now actual native splits for **three pairs (12/54; 29+25)** and **four pairs (14/67; 35+32)** on one real K6. The three-pair graph comes from splitting one rim site of the known Sulanke K6 join C5 and retaining three disjoint edges on the six resulting real port sites. The four-pair graph uses a new free ownership chart, not duplicated old clique vertices. Four is optimal for disjoint pairs completely joined to a K6: the cross edges form K6,2t, which would require 12t edges against a two-page bipartite capacity of 8t+16 for t pairs.

On the four-pair chart, two actual links between pairs fit on **14/69**, and three fit on **14/70**, making the eight port sites one actual P8. This provides a connected placement rather than a disconnected matching. In every nine-word the complete port graph is coloured from the same three unknown hues. All port words that respect its actual edges and use only those three hues extend after the old K6 colours are fixed. The supplied graphs have proper eight-words.

## A genuinely different native representation of pair intersection

Use an actual K5 instead of K6, joined to seven light sites. Four light sites are pair endpoints x–y and z–w. The other three form a path u–v–t. Both x and z see all three path sites; w also sees u, and y also sees t. Those are all the light edges. This has an actual **12/57** drawing with **27+30** edges.

With four colours available on the light side, if x,y,z,w take four distinct colours then u is forced to y's colour and t to w's colour; all four are then unavailable at v. Conversely a proper pair assignment with an intersection has an extension: if x=z, the two endpoint lists each have at least two colours and the middle has three; if x and z differ and y=w, use the remaining fourth colour on both ends and the shared y/w colour at the middle; if y=z or w=x, one end has both remaining colours available so choose the two ends alike and use the other at the middle. This is the same abstract pair intersection as the K6 cap but uses a real crosswise path and two inequivalent pairs of external contacts. The verifier directly enumerates every prescribed four-colour pair assignment and checks 120 ordered modes. This graph also has a proper eight-word.

Neither construction is a ten-colour witness. The advantages are geometric: use one body for many exact pair demands, or use the distributed gate when an actual crosswise path is a better overlap than universal spokes into a private K6.

Run `python verify.py` for an independent Python standard-library replay of the literal spherical rotations, edge identities and proper words.
