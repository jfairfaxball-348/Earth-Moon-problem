# Separator capacity and Euler slack for a two-page graft

Let (eta(H)=|E(H)|-|V(H)|+c(H)) be the cycle-space dimension, with (c) the number of connected components. For a biplanar graph (G) on (nge3) and any proper subset (S) of its vertices,
[
6n-12-|E(G)| ge 2(c(G-S)-1)-eta(G[S]).
]
The same bound on an induced subgraph is valid. This strengthens the Euler screen precisely when a graft creates more separated regions than its shared sites can enclose.

**Proof.** In a sphere triangulation (T), the embedded induced graph (T[S]) has (eta(T[S])+1) complementary regions, by Euler's formula for a disconnected plane graph. Each region contains vertices of at most one component of (T-S). Indeed, a path in the region can be followed through successive triangular faces. Every crossed edge has a vertex outside (S), and each consecutive pair of such vertices is equal or adjacent in its triangular face. Thus (c(T-S)-1leeta(T[S])).

For a planar layer (P), extend it on the same (n) vertices to a sphere triangulation by adding (delta=3n-6-|E(P)|) edges. An added edge with both endpoints outside (S) can reduce (c(P-S)) by at most one. An added edge with both endpoints in (S) can increase (eta(P[S])) by at most one. The two types are disjoint, so (c(P-S)-1ledelta+eta(P[S])). In both layers (c(P-S)ge c(G-S)). Finally, the two cycle spaces on (S) have disjoint edge support and sit inside the cycle space of (G[S]), so their dimensions sum to at most (eta(G[S])).

## Applied examples and what to retain

- Both **31/174 exact-ten two-hole targets** from Agent A's [root-list and palette-outlet handoff](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/c71e04037cda6df3684955a6b6a7f2d1df1f3107) have a four-label cut at each positive pocket. The cut induces two independent edges. The two sheets need at least two units of total slack; the target has none. This excludes both entire graphs and does not invalidate their underlying native components or the logical proof.
- Agent B's **28/156** quiet-pentagon saturated graft has a four-label separator inducing a cycle. That provides one unit of capacity, still one short. Six separately identified one-edge exchanges do open a real cross-path in the abstract graph, but the new sole cross edge has only one possible common neighbour on the separator. At zero slack it would need two different triangular third vertices on its own sheet. That is a second quick screen before any placement attempt.
- For a new full graft, choose an already drawable cyclic shared dock, retain two actual external routes that can be owned on different pages, or allocate real degree/density slack up front. The sparse 17/82 rank-eight panel gains five slack units each time it replaces a 12/57 panel, so the exact smaller-target obstruction is not an exclusion of that sparse redesign.

Run `python -S verify.py` to check the labelled cut data and bridge witnesses.
