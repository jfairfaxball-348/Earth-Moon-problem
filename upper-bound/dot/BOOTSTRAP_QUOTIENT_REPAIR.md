# Bootstrap quotient repair (arbitrary graph order)

29 December 2026, 22:32 UTC. This is an all-order reduction, not an all-order proof of the Earth–Moon upper bound. It specifically targets the obstacle that a bounded identification may make a nonplanar quotient.

## Lemma (unrestricted size, unrestricted degrees)

Let G be a finite simple graph and k a positive integer. Select pairwise disjoint nonempty independent subsets P_1,...,P_t of V(G). Write P for their union. For each v outside P let

    r(v) = sum_i max(0, |N(v) intersect P_i| - 1).
    tau(v) = max(0, d_G(v) - (k-1) - r(v)).

Starting from empty S, repeatedly insert any v outside P union S with |N(v) intersect S| >= tau(v); let S be the final closure. Form Q by deleting S and identifying each P_i to one vertex (remove duplicate edges). If Q is k-colorable, so is G.

Proof: Lift a proper k-coloring of Q to G-S; independent groups have a single color. In reverse insertion order, the currently uncolored neighbors of v include all earlier members of S. Among the remaining neighbors, each P_i contributes at most one distinct forbidden color. Thus at most d_G(v) - |N(v) intersect S_earlier| - r(v) <= k-1 distinct colors are forbidden. Greedy extension succeeds. This argument has no bound on |G| or |S|. The closure is order-independent by monotonicity. Q need not be biplanar during the process. Only the terminal Q needs to be biplanar (and smaller for a minimal-counterexample argument), or directly k-colorable.

Equivalent stronger formulation: identify the independent groups in all of G, then iteratively peel vertices of degree at most k-1 in the quotient, **including identified classes**. If the remaining k-core is k-colorable, the whole quotient and G are k-colorable. Keeping ports pinned gives the threshold version above; peeling ports can only help.

For k=11, a degree-11 root x with two independent neighbors in a group activates automatically. An activated degree-11 vertex without savings needs one earlier neighbor; a degree-12 vertex without savings needs two. A high vertex is handled with its actual threshold, not omitted. Every face-adjacent chain of triangular faces whose new apex is an unpinned vertex of degree <=12 propagates from an activated edge. In a terminal inactive set, every unpinned degree-11 vertex has no activated neighbor, every unpinned degree-12 vertex has at most one, and an active-edge face apex outside S must be a port or degree >=13. These are global closure constraints, not bounded-size enumeration.

## Fixed adversarial test: published tbA (492 vertices)

The existing tbA data (two sparse6 planar layers in `tbA_layers.s6`, from public rStation post 74, previously checked as two 1470-edge triangulations) has 24 degree-11 and 468 degree-12 vertices. Earlier one-pair/small identification repairs fail on this test bed. This test is not a new graph-order frontier: it measures whether the all-order mechanism survives a known obstacle.

For each root x of degree 11, enumerate independent pair matchings among the 11 neighbors, keeping ports pinned; stop at the first successful quotient. 23/24 roots admit a two-pair witness with activation of every vertex except the four ports, leaving a quotient on just two vertices. At root 225, all 15,291 nonempty pair matchings failed (maximum activation 4). Enumerating independent partitions rather than just matchings found a two-group witness, P_1={52,226,272,318,342}, P_2={232,348,389}, which activates every vertex except eight ports, again a quotient on two vertices. Thus all 24 roots admit a two-group full flood. At root 0 the groups are {8,147}, {256,484}; first active vertices include 0,42,298,297, spreading from those seeds through the triangulations.

`bootstrap_repair.py` reproduces the exact probe, and `bootstrap_tbA_witnesses.json` records all groups, deletion counts and one greedy coloring's color count. `verify_bootstrap_compact.py` independently reconstructs activation from groups, validates both input layers' planarity, checks every extension inequality and reconstructs a valid coloring checking every original edge. Different activation order can change greedy color count. Verified all 24 roots with the independent script.

    python bootstrap_repair.py tbA_layers.s6
    python bootstrap_repair.py tbA_layers.s6 --root 225 --mode partitions
    python verify_bootstrap_compact.py tbA_layers.s6 bootstrap_tbA_witnesses.json

## The actual all-size obligation

We must prove that in every minimal non-11-colorable biplanar graph some independent grouping yields a smaller biplanar or 11-colorable terminal quotient/core. A successful flood in tbA does not establish this; tbA itself is known colorable. Local single-pair obstruction is no longer a barrier to arbitrary propagation. The next structural target is to show high vertices/ports cannot fence off all possible seeds, or to exploit the boundary constraints of a remaining core. For four high vertices, any flood swallowing all low nonports with at most seven independent groups leaves at most eleven vertices and suffices. More generally a high-induced subgraph colorable in 11-t colors plus t ports suffices. Do not assume the flood always reaches every low vertex: barriers and separating structures need proof.
