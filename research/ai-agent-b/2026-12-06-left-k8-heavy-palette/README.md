# A heavy-contact K8 cannot force equality on the left terminals

Keep the old 19-label, 95-edge left piece and add eight new labels inducing a clique. Assume each new label has at least two old contacts (equivalently, each new degree is at least nine in the augmented graph). If the graph is biplanar, it has a proper nine-colouring with terminals 7 and 8 **different** in either of these cases:

* At least one new label has nine or more old contacts.
* No new label has nine or more old contacts, and at least two have exactly two old contacts.

This allows arbitrary page assignments and re-embedding. An uncovered K8 case has at most one degree-two old-contact row and no heavy contact row. The hypothesis on minimum new degree is essential to the stated scope; peeling down to a smaller clique is a different case.

## Hall reduction

The total old contacts are at most 27 by the planar edge bound at order 27. Each old palette used below is a proper literal nine-colouring of the old piece with the terminals different. For a new label, its available list excludes colours seen on its old contacts. A subset of size d violates Hall only if its rows all see a common set of at least 10−d colours. With at least two contacts per row, that costs d(8−d) contacts over baseline. The extra budget is only eleven, leaving d=1,7,8.

If there are two rows of size two and none of size at least nine, d=1 and d=7 cannot fail. Take an old palette isolating one of the contacts of a size-two row. No old label sees all eight new labels, because that would give K9. Thus the isolated colour appears at that row but cannot belong to the common seen set of all eight rows, which has size at most one. This also removes d=8.

## Heavy case

There is just one heavy row, with 9–13 contacts. The simultaneous presence of seven rows each having at least three contacts is incompatible with the budget: even if the heavy row is one of those seven, the total is at least 9+6·3+2=29. Hence d=7 cannot fail. There must be at least one light row with exactly two old contacts.

Fix the old set T *missed* by the heavy row. Use the old palettes that have a whole colour class inside T. These eliminate every single-row obstruction, so an obstruction would need d=8 on every such palette. Consider the two old contacts U of a light row.

1. If either member of U is isolated in any such palette, its colour cannot be seen by every new label (K9). So U lies in the set of old labels never isolated together with a colour missing on the heavy row. A subset-union transform gives 4,602 complements T with at least two such labels.
2. In every palette under consideration, U must be rainbow and the heavy row must see both its colours. Keep exactly these pairs and group those with the same two-colour signature across the palette bank. This gives 13,862 signature groups.
3. Every other new row must hit each of the two colour classes of U in every such palette. Their hitting sets are generated exactly: start with the empty set, branch on a missed class, and discard all sets containing an earlier set. This yields the minimal contact sets. Removing contacts down to these minimal sets cannot create K9 or increase the budget. For each group, enumerate multisets of seven such sets, respecting the total contact budget and rejecting an old clique of order r that has 9−r common neighbours in the new clique. No group admits a multiset.

A subset of the old palettes suffices for this argument; the replay verifies every one of the 87,000 rows literally, without relying on roster completeness.

## Replay

    g++ -std=c++17 -O3 isolated.cpp -o isolated
    g++ -std=c++17 -O3 signatures.cpp -o signatures
    g++ -std=c++17 -O3 hitting.cpp -o hitting
    python check.py ./isolated ./signatures ./hitting

The shared input is the palette archive from the [two-triangle left result](../2026-12-06-left-two-page-triangle-reduction/README.md).
