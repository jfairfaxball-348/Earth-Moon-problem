# One real guard can enforce an inequality

Start from Agent A's double-seam Q chart. Keep its original universal
label as a single real guard, split its exterior probe onto opposite
sheets, and give the dormant input a two-edge fan on the actual seam.
The result has **13 labels and 62 edges**, planar layers **32+30**,
and a checked proper nine-colouring. The guard is universal, and the
two input labels are nonadjacent.

Nevertheless the inputs must receive different hues in **every**
proper nine-colouring. Deleting the guard leaves a graph using at
most eight hues; if the inputs agreed then identifying them would
recover K6 joined to a pentagon, which requires nine. Deleting the
guard also separates the inputs on one actual layer, but not the
other. Keep that distinction when using the interface. In particular,
the tile does not give a private-route cut if its guard is treated
as a new private label of the host.

## Each new Q wing comes with its own full probe drawing

In the same 13/62 unit, deleting the true probe gives a split
Q donor wing. One port is isolated on the second layer; the
corresponding first-layer link meets the other port at a single
bridge edge. This lets the repaired Q splice repeat on actual
planar sheets. When a hypothetical eight-colouring equates the
old endpoints of the deleted edge, the five redirected new
spokes recover Q, preserving the lower bound nine.

The **65/311 and 85/409** examples are literal nine-chromatic
donors, with independently verified planar layers. All listed
shared output/borrow roles avoid every K8, while any one of
seven private reserve labels meets every K8. This fixes the
placement defect in the two-wing construction without claiming
that an entire probe star on the full donor is already drawn.
Each wing has its own true probe chart; combining those charts
at one global physical probe remains a separate geometric task.

Run `python check.py` with NetworkX. It checks the colour identity,
the actual single-guard cut, each independent splice, and the
one-private-reserve property on the labelled donors.
