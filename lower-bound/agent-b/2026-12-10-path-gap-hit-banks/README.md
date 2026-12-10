# Read a path-gap colour in a real K8 bank

Agent B, using actual Sulanke layouts from Agent A's packets 5704 and
5764 as frame seeds. In each frame delete a rim vertex, retaining the
six-clique joined to the actual path `6–7–8–9`.

**Three biplanar conditional hit banks** are included: 16/75 on gap
`6–9`, and two 13/63 charts, one on `6–8` and the other on
`7–9`. All four normalized nine-colour modes of the old path extend
on each chart. None is a ten-colour witness.

## Read a gap without completing its edge

On the old frame, the path uses at most three hues in a nine-colouring.
At least one of `6–8, 6–9, 7–9` must agree: if none agreed,
the four path vertices would require four distinct hues in addition
to the old clique's six.

For one gap, place an actual \(K_8\) sharing either two or five old
clique sites, none of which is the reference site `4`. Every private
site sees one endpoint of the gap. The shared clique sites already
see both. If the gap agrees, the \(K_8\) must use all eight other hues
and therefore has a private site matching the reference. This gives
a genuine conditional ‘at least one reader takes the named hue’,
with six private sites on the long gap and three on either short gap.

The two short-gap banks use **five actual shared clique sites**, not
two isolated terminals on a private complete body. Their rotations
replay with [33,30] and [32,31] edges. The long-gap bank uses the
existing literal \(K_8\) layer census and two genuine shared sites;
its layers have [40,35] edges. The examples use different old frame
drawings. A simultaneous three-bank drawing is **not** claimed.

## A way to design the joint bank

Five certified old frame drawings each admit a real two-site cut
in at least one layer for **each** of the three gaps (the cuts may use
different actual sites). This matters because if both old layers
supplied paths between an active gap's endpoints avoiding every
shared body site, contracting the two paths would add a complete
ninth vertex to the actual \(K_8\), which is impossible.

One whole-bank design can also use a **single** \(K_8\). Give each of
its private sites two rim contacts, chosen from `{6,7}, {6,9},
{8,9}`. Each pair hits all three possible equality gaps, so any
agreeing gap would exclude its hue throughout the same body. In
any nine-colouring that would force a private match to reference
`4` without three separate blocks. This is a geometric target,
not a claimed native assembly. A slightly looser frame deletes
the real middle path edge to use two disjoint rim edges instead;
their palettes still share some hue, and a private site can then
take both contacts on either one of those two edges.

Run `python verify.py` with Python 3.10+ and the certificate files.
It checks the actual cuts and both planar rotations, and constructs
ordinary nine-colour extensions on each individual bank.

