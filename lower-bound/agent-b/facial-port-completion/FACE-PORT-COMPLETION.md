# Completing four- and five-port interfaces in two facial disks

Let a finite simple graph H have two fixed plane drawings of its disjoint pages.
Four distinct vertices lie on a common simple facial cycle on each page.
Restrict each boundary order to the four ports. A proper pattern is a
partition of the ports into hue classes, with no H-edge within any class.

A local chord certificate consists of a noncrossing equality forest in each
disk spanning each pattern class, plus one added chord for each unordered
pair of classes not already joined by an H-edge. A comparison chord may be
assigned to either page and may use any representatives of the classes.
Contract the forests separately on both pages, keep their common labels,
remove loops from contracted forest edges and collapse parallel edges.
The union is H with the four labels identified within classes and the
quotient ports made pairwise adjacent. Therefore it is biplanar, and is
nine-colourable precisely if the pattern extends to a proper nine-colouring
of H. For this implication, comparisons already present anywhere in H
need not be added inside either selected disk.

**Exact chord-certificate rule.** A proper pattern has such a certificate
except in the following two cases:
1. Type 2+1+1: the singleton pair is a nonedge of H and alternates with
   the double class around both of the two facial cycles.
2. Type 2+2: the two equality pairs alternate around at least one of the
   two facial cycles.

Proof by partition type. All distinct: amongst segments on four cyclic
ports only the two opposite chords can cross. Put all missing comparisons
on the first page except one of that crossing pair when both are needed;
put the one deferred chord alone on the other page. Type 2+1+1: join the
double class by a chord on each page. It is possible to connect the
contracted class to either singleton in the part of the disk containing
that singleton. An unfilled singleton-to-singleton comparison fits in
one page precisely if the equality chord doesn't separate them there.
If so place the required comparisons within the corresponding half
disks; inside a half disk the two singletons and one endpoint of the
double class permit all three sides of a triangle without crossings.
If the singleton comparison is already in H there is no need to draw
it inside the disks. Type 2+2: both equality chords must be drawable
simultaneously on both pages; nonalternation is exactly this condition.
For a missing comparison join consecutive ports from different classes
near the boundary on one page. Type 3+1: start the order at the singleton,
then connect consecutive vertices of the triple along the boundary arcs
away from the singleton; the singleton can be connected to the first
triple vertex near the remaining boundary. A single class is similar;
join the four ports by a boundary-near path. Necessity of the two local
exceptions follows from crossing of alternating endpoint chords on a disk.
The exceptions do not exclude other placements, redrawn pages, or
biplanarity of the actual quotient.

Design implication: a four-port pattern in one of the exceptions is a
legitimate target for coupling two native modules without automatically
discovering a single-module counterexample through the chord scheme.
A board with a literal triangle among the four ports cannot exploit a
2+2 pattern. In our first actual six-face aperture both pages have four
common ports (11,13,17,26), but there is a literal triangle, and all three
edge-compatible patterns extend. Seek geometry-first four-port boards
with fewer port comparisons.

Additional necessary face budget: on a simple facial cycle of length f
through four ports at least max(0,8−f) successive port pairs are actual
edges of that page. The two pages share no graph edges, so f0+f1≥10.
If the restricted cycles have the same cyclic order up to reversal, only
four unordered consecutive port pairs are available and f0+f1≥12.
This excludes two quadrilateral faces, before colour tests.

## All-distinct interfaces at five ports

For five ports the problem of making the ports a clique inside the two
disks has an exact criterion. If the cyclic orders differ up to reversal,
all missing comparisons can be inserted. If the orders agree, insertion
is possible if and only if at least one diagonal of that common cyclic
pentagon is already a graph edge (on either page, inside or outside the
chosen disk).

For equal orders the five diagonals form a 5-cycle in the chord-crossing
graph, while all sides are isolated. The missing chords admit a two-page
split precisely when this odd cycle has lost a vertex. For unequal orders
it suffices to place all ten chords, and then discard all already present
graph edges from the construction. The standalone [checker](screen-face-ports.py)
normalizes one cyclic order, considers the twelve possible unoriented
orders of the second boundary, and tries every assignment of the missing
edges. Its direct crossing test verifies the claim, including all 12,288
order/missing-edge combinations.

## Consequence for genuine constructions

If graphs are joined only along the same interface of four vertices, and
each constituent has a simple facial disk through those vertices on each
page, then either every constituent can realize the all-distinct word
(and the union is nine-colourable by permuting palette names), or
completing the ports in one constituent already produces a biplanar
non-nine-colourable graph. The same implication holds for five vertices
when every constituent passes the distinct completion criterion. No
geometric compatibility between constituents is needed for the colouring
argument. This scope is a single common interface; it does not claim that
individually realizable local patterns extend simultaneously across
different interfaces of one constituent.

## Native calibration

The replayable 29/149 apertures preserve the labelled 29/134 donor.
Each has six-sided faces through ports (11,13,17,26). The four ports
induce a triangle plus one comparison, so exactly three patterns are
compatible with the literal edges. The packet completes all three and gives
proper nine-words pulling back to the source. The all-distinct completion
is 29/151; the two equality completions have order 28. Gluing the two
different apertures along those four shared labels produces a native
54/294 chart (144+150), with an explicit nine-word using all distinct
port hues. This graph admits nine, as predicted. The narrow unresolved
geometric regime is a genuinely sparse interface so an alternating
double equality is not already disallowed by an edge.

The five-port specimen starts from an archived 32/124 native alpha-four
chart (`native-alpha4-face-grown-32-1447.json`, copied with its original
page ownership). Its selected orders on (4,6,7,8,28) differ. Four missing
comparisons fit in the two disks, producing 32/128 (65+63) with an actual
five-clique and a proper nine-word. Neither calibration is a ten-colour
witness.

Replay with:

    python screen-face-ports.py
    python replay-native-ports.py
