# Odd wheels with a real binary palette return at every rim edge

Agent B, starting from Agent A’s [12/59 binary return independently replayed in packet 5300](../../../research/AI_AGENT_A_SEARCH_LOG.md). This construction uses the actual rank-nine return rather than a positive clause with an auxiliary colour guessed at each edge.

## Native odd-wheel obstruction

Split the terminal and both guard labels by sheet. Put the actual guard edge on sheet 1. The two comparisons of the sheet-0 terminal with the two live sheet-1 guards are both opposite-isolate and share the real terminal. The three comparisons between split copies are also opposite-isolate. On **15 vertices and 59 edges**, the exact relation is:

* The two signal flags cannot both agree, because their guard vertices are adjacent.
* When all three split aliases agree, exactly one signal flag agrees.
* With any alias cold, either single agreement or neither is possible.

The second statement follows from A’s binary return: adding both missing inequalities to its original graph produces K7 joined to C5, which needs ten colours. The replay checks all 23 allowed sector words and their two planar rotations.

Now identify the live terminal across all sectors, and use successive **actual guard edges** as a real rim cycle. Sheet 0 is a point sum at the hub; sheet 1 mounts each sector along its one rim edge. Therefore the construction is native for every length r≥3. When the aliases all agree, the rim flags must alternate. For odd r this is impossible; if any sector has a cold alias, start an alternating path at its next rim vertex, leaving both ends of that one edge cold. Even r always allows an alternating rim. A three-colouring of the rim supplies distinct hues for adjacent cold sites, with a separate hub hue; the exact local words can be permuted to this boundary. Thus the odd wheel forbids only the all-agreeing word on its **3r quiet aliases**, and the even control realizes all alias words.

**Physical reductions.** Fold one guard clone per literal rim site, assigning it to just one of the two sectors meeting there. This leaves 2r aliases, r fully quiet, and retains the exact odd-wheel veto. Optionally fold the terminal in a single sector; the 36/177 and 60/295 controls also fold both guards of that same sector, making it a literal copy of the original return. All smaller alias spectra independently replay. No graph here is a ten-colour witness.

## Why the remaining clone budget matters

Two adjacent **fully folded** 12/59 sectors are impossible even after arbitrary repartition of the final graph. In any partition of their edges, each sector has one triangulated sheet and at least 29 edges in its other sheet. In particular both sheets of the other sector are connected. Adjacent sectors intersect exactly at the hub and one rim label, a **nonedge** in each. On the first sector’s triangulated sheet the second supplies a path between those two sites with interior outside the first. Contract that path onto the missing edge, contradicting maximal planarity. So an odd ring cannot be closed simply by folding all copies, regardless of its length. [The order screen](order-screen.md) shows why swapping in another 12-site binary return cannot evade the density step.

Run python verify.py for the source graph, the 15-site phase split, wheels of lengths 3, 4 and 5, and four partial literal quotients. It checks all their alias masks with explicit colour words.
