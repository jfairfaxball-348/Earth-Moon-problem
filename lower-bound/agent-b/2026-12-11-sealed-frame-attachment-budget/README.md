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

Take the 28/153 target and open a physical edge from the existing guarded endpoint (p) of (g={p,q}) to a private old site (z). The frame now has three gaps (t,pq,pz). Each bank site covers both shared-head gaps by seeing (p), or by seeing **both** (q,z). The existing (p)-to-sleeve cover simultaneously separates either matched head gap from a matched sleeve gap. The real (qz) edge prevents the two (p)-headed gaps themselves from agreeing simultaneously. The same two-hit vs one-spare proof therefore works after the actual frame change. The labelled example has 28 vertices and 154 edges, exact chromatic number ten, and no literal (K_9). Its planar split is excluded by the argument below.

A first necessary condition for that example is: **at least one sheet must disconnect the old ten-site frame.** As before any exterior component can see at most one end of (t). It also cannot see all three of (p,q,z), since contracting the exterior component onto (p) would restore both missing head edges, again yielding a (K_9). Thus each exterior component has at most three attachments. Every three-attachment component sees at least one of (q,z), and therefore meets the two bank sites (J) that see both. If both frame sheets were connected, each exterior component would contribute at most (3c+1) if it has three attachments, and at most (3c-1) otherwise. Because (J) induces a clique, at least one sheet has all of (J) in a single exterior component: if the restriction to (J) is disconnected on one sheet, its complement is connected on the other. Thus over the two sheets at most (|J|+1=3) components can have three attachments. The both-connected cap is (42+6(18)+3=153), below 154.

Run `python -S verify.py` for the labelled data and actual colour-incidence checks.

## Complete exclusion of the recorded 28/154 shared-head target

**The split is now ruled out**, by accounting for the two low-degree head labels. This uses their actual neighbourhoods, not the edge deficit alone. Write (p,q,z) for the shared head and its two leaves, and (J) for the two common exterior neighbours of each of (q,z). There are 18 exterior vertices. After accounting for the 42 old frame edges, the sheets would have to contribute (154-42=112) exterior edges.

1. For an exterior component with (c) vertices, attachments (d), and touched frame components (h), the preceding contraction bound is (3c+2d+h-6). A component with at most two attachments contributes at most (3c). A three-attachment component contributes at most (3c+h), and touches at least one of (q,z), hence meets (J). So there are at most two such components per sheet. If there are two, each has just one of the two (J) sites. Each attached (q) or (z) is then pendant in its exterior piece. If such a pendant attaches to a frame component counted just for it, deleting that attachment before applying the bound saves two edges (otherwise it saves one). More generally, deleting (a) pendant attachments and leaving (h') touched frame components saves (a+h-h'). This applies also when two are pendant: a three-attachment piece has at least two exterior vertices, because no exterior vertex is adjacent both to a (t)-endpoint and to either leaf.
2. A frame restriction has at least 18 edges. If it has three components, its only possible sizes are (8,1,1) with 18 edges; the other frame sheet has 24. On the three-component sheet, one three-attachment piece can contribute at most (3c+3). If there are two, their pendant leaves reduce each gain to at most one: for (h=3) those leaves each account for their own frame component, and for (hle2) the saving is at least one. Consequently that sheet contributes at most 57 exterior edges. The opposite sheet contributes at most (78-24=54), short of 112 in total.
3. Both frames therefore have at most two components. Each sheet now contributes at most (54+2=56): one three-attachment piece gains at most two, or two such pieces gain at most one each as above. Both must attain 56. A connected frame gives at most 55 (each of two three-attachment pieces would gain nothing after the pendant deduction), so both frames are disconnected. Their 42 edges force 21 each, with one isolate and a triangulated nine-site component. Each full sheet thus has 77 edges.
4. No leaf (q,z) can be the frame isolate. If that sheet has one gaining three-attachment piece, attaining 56 forces this piece to gain two. It meets the isolate and two active terminals. Adding the active-terminal edge gives a triangulation of the piece, in which the isolate would have degree at most two because it has only its two exterior neighbours. If there are two gaining pieces, each must gain one, which a pendant isolated leaf cannot do. Nor can one of the other non-port private labels be isolated, as it has no exterior edge and 77 edges exceed the planar cap of 75 on the other 27 sites. The only possible isolated labels are (t_0,t_1,p). The isolates on the two sheets must be distinct and not joined by a frame edge. Hence they are (t_0,t_1).
5. Each gaining piece therefore attaches to its isolated (t)-end plus two active head labels. The two active labels lie on one face of the active frame triangulation (the connected exterior piece stays in one region of it); they must be (q,z), the only adjacent head pair. With two such pieces on a sheet, each has both leaves pendant and cannot achieve the needed gain of one. With just one, it must gain two: the piece plus (qz) is a triangulation. Each leaf then needs two exterior edges, in addition to (qz). Both sheets would need those same two edges at each leaf, impossible.

The two-leaf, two-row design has thus reached a different obstruction from the intact frame. A physical redesign needs more than two exterior neighbours at at least one leaf, or different head/sleeve roles; simply remounting this graph cannot work.
