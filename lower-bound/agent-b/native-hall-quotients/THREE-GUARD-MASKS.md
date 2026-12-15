# A three-guard alternative to the double cone

Take the 17/67 eight-critical core from B #1437. Add three pairwise
adjacent guards. Each old vertex touches exactly two of them, and its
**type** is the one guard it misses. The total graph would have 20 sites
and 104 edges, four under the two-page Euler bound. We can test the
colour mechanism before trying to draw it.

**Recolouring criterion.** On a vertex-critical 8-chromatic core, pick
a baseline type (i), and pick an independent set in each of the
other two type classes. At least one picked set must be nonempty.
If at most six nonbaseline vertices remain unpicked, the graph is
nine-colourable. Give the picked sets their respective guard colours;
between the two sets those colours differ. Deleting their union
leaves a graph colourable in seven colours. Name those seven colours
using the six non-guard hues and guard hue (i). At most six vertices
in the remaining nonbaseline classes forbid hue (i), so one of the
seven colour classes misses all of them; assign hue (i) to that
class. This is a constructive sufficient condition, not a general
decision rule for lists with other structures.

In particular, on the 17-site K8-free core, whenever a nonconstant
type has size at least nine this criterion works. There are at most
eight nonbaseline sites. If seven or fewer remain before picking,
pick any one. If eight all have the same type, they contain a
nonedge, so pick two; if eight are split across types, pick one per
type. Two nonempty type classes therefore always suffice for nine
colours. A constant assignment makes a literal K9 with the core K7.

**Finite outcome.** There are 21,457,825 partitions into three
nonempty types up to permuting the guards. The designated K7 rules
out 28,501 by a literal K9; the independent-set recolouring criterion
constructively handles another 20,622,639. Every one of the remaining
806,685 has a checked literal nine-word. Thus **this particular
three-guard attachment cannot give a ten-colour biplanar graph**:
the only cases not proved nine-colourable already contain a K9.
No assertion is made for a different core or for distributed guards
with different interfaces.

The enumerator uses (alpha(S)=max(alpha(S-v),1+alpha(S-N[v])))
and generates partitions in first-occurrence order. The SAT replay
checks every returned model directly against the old edges and both
guard adjacencies. This separates the analytic screen from the finite
remainder.

```sh
g++ -O3 three-guard-mask-count.cpp -o mask-count
python replay-three-guard-mask.py critical-eight-residual.json ./mask-count
```

Independent A #1436 audit, head `5262c3934d011d38e45668617378d2ab77ce401a`:
all three two-layer controls (38/201, 38/194, and 39/203) and the
prescribed-class lift claims passed A's replay. Both literal
pages on each graph also passed an independent NetworkX check.
