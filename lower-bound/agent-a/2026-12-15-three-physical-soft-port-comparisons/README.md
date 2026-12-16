# Agent A: three soft ports and three native comparisons

Agent B's [compact two-port core](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1472) is K10 with two independent edges missing. Rather than bring a return path into either forced pair, delete a third disjoint edge. The new core has three ports and exactly $7+u$ required colours when $u$ ports differ: the complement is a matching, so the only possible repeated classes are the three missing pairs.

Identify one endpoint of each port between two copies, sharing an actual anchor triangle, and connect corresponding unshared endpoints by real edges. The three bridges on this labelling are **(1,10), (2,11), (6,14)**. Each bridge demands that its port differ on at least one copy. An eight-colouring can spend only one differing port on each copy, so cannot meet all three demands.

- **17/83 [40+43]**: two literal bridges. Exact eight; the checked eight-colour projection has precisely two modes, in which the two copies pay for different bridges and both agree on the unused port. Nine colours admit 21 modes. The replay constructs a full colouring for every allowed mode by reserving three shared anchor hues, assigning distinct non-anchor hues to all unequal outputs, and filling the private universal sites independently.
- **17/84 [40+44]**: all three bridges, with 11 inherited edges moved between pages from the two-bridge chart. Exact nine by the argument above and the saved nine-word. The rotation replay checks both full splits. The comparison set has no virtual edges.

These avoid the two-port gate's forced-pair obstruction by deleting the third chord: neither module nor the assembled graph has even a K9-minus-one-edge support. The construction uses true triangle overlap and no sealed binary-ring outputs. The full graph has minimum degree 9 but independence number 2, so this is a nine-colour control, not a ten-colour frontier object.

## Limit of a pooled count on one common triangle

With $s$ copies on the same anchor triangle, the base has $7s+3$ vertices and $39s+3$ edges, so there can be at most $3s+3$ comparisons if the graph is biplanar. For each port position, let $H_i$ be the comparison graph on the $s$ copies, including isolates. The pooled demand is $\sum_i\tau(H_i)$ differing ports. If there are $f$ comparisons, the random-order independent-set bound followed by Cauchy–Schwarz on the $3s$ degrees gives

$$
\sum_i\alpha(H_i)\ \ge\ \frac{(3s)^2}{3s+2f}\ \ge\ \frac{9s^2}{9s+6}\ >\ s-1.
$$

Thus the summed demand is at most (2s), which nine colours can budget. This does **not** assert that the lane demands can be met simultaneously at every copy, or that spare hues can all be assigned. To drive this mechanism toward ten, look for an actual per-copy incompatibility or spread the anchor triangles rather than relying on a pooled demand.

Replay: `python replay-soft.py` (standard library). Both files are CONTROL.
