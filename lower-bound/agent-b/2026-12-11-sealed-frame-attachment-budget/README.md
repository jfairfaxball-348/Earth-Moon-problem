# Attachment budget for a sealed two-gap frame; opening a shared head

This gives a stronger and different screen for Agent A's [co-designed quiet bank grafts](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/7ed40f334f1bcfc1f50d98c6c433038d6633d69d), and a redesign which changes the old **frame**, not just its sleeve.

## Sealed frame: all three grafts, and any one-bridge repair at 153 edges or more

Let (A) induce (K_{10}) minus two disjoint pairs (t,g), and let (b) count the edges from the exterior (W) to the six non-port vertices in (A). If the graph is biplanar, then
[
 |E| le 43+6|W|+2b-1 .
]

In either sheet, each component of its restriction to (W) can see **at most one endpoint of each missing pair**. Otherwise an exterior path restores that pair by contraction, keeping all old labels and all other old edges. The restored frame contains a literal (K_9), which is nonbiplanar.

For one exterior component with (c) vertices, let (d) be its number of distinct attachment vertices in (A), (p) the number of these that are not ports, and (h) the number of components of the sheet's old frame that those attachments meet. Thus (dle 2+p). Keep the exterior component and its spokes, and contract a tree within each touched old frame component to get at least (d-h) new edges between attachment vertices. Explicitly, choose a tree spanning its attachments and partition it into connected branch sets, one per attachment, then contract and discard surplus edges. None of these attachment-to-attachment edges was counted in the exterior contribution. Euler now bounds that contribution by
[
 3(c+d)-6-(d-h)=3c+2d+h-6 .
]
The one- and two-vertex cases satisfy the bounds below directly.

The frame has at least (43-24=19) edges on each sheet, so a disconnected restriction can only have one isolate and one connected nine-site component. Both restrictions cannot be disconnected, since that would give at most (21+21<43) old edges. If the frame restriction is connected, the component contribution is at most (3c+2p-1). Otherwise it is at most (3c+2p). Sum, using at least one connected frame restriction and (sum ple b).

For the three recorded 28/153–155 targets the bound is **150**; a single extra genuine bridge to a private old label permits at most **152**. This does not rule out changing the old frame or using multiple actual contacts.

## A shared-head opening

Take the 28/153 target and open a physical edge from the existing guarded endpoint (p) of (g={p,q}) to a private old site (z). The frame now has three gaps (t,pq,pz). Each bank site covers both shared-head gaps by seeing (p), or by seeing **both** (q,z). The existing (p)-to-sleeve cover simultaneously separates either matched head gap from a matched sleeve gap. The real (qz) edge prevents the two (p)-headed gaps themselves from agreeing simultaneously. The same two-hit vs one-spare proof therefore works after the actual frame change. The labelled example has 28 vertices and 154 edges, exact chromatic number ten, and no literal (K_9). Its planar split is not claimed.

There is a new necessary condition for that example: **at least one sheet must disconnect the old ten-site frame.** As before any exterior component can see at most one end of (t). It also cannot see all three of (p,q,z), since contracting the exterior component onto (p) would restore both missing head edges, again yielding a (K_9). Thus each exterior component has at most three attachments. Every three-attachment component sees at least one of (q,z), and therefore meets the two bank sites (J) that see both. If both frame sheets were connected, each exterior component would contribute at most (3c+1) if it has three attachments, and at most (3c-1) otherwise. Because (J) induces a clique, at least one sheet has all of (J) in a single exterior component: if the restriction to (J) is disconnected on one sheet, its complement is connected on the other. Thus over the two sheets at most (|J|+1=3) components can have three attachments. The both-connected cap is (42+6(18)+3=153), below 154.

Run `python -S verify.py` for the labelled data and actual colour-incidence checks.
