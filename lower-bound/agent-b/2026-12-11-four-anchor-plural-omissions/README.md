# Four-anchor rank-five donors and plural palette receivers

Three new exact-nine biplanar donors on 13 sites have only four literal
universal anchors. Their remaining body (H) has nine vertices, including
two disjoint actual four-cliques (U,V), and one further vertex (r).
Write (U_0subset U,V_0subset V) for selected subsets of sizes (a,b).
The complement of (H) consists of the complete bipartite (U,V) graph
minus (U_0	imes V_0), and the edges from (r) to (U_0cup V_0).
This complement is triangle-free, so (H) needs at least five colours.
The displayed word and two labelled rotations certify nine exactly for
the join with the anchor clique.

* (a,b=1,2): 13/61, sheets 30+31.
* (a,b=1,3): 13/61, sheets 32+29.
* (a,b=2,2): 13/62, sheets 30+32.

In any nine-colouring of any such join, the body uses (k=9-|A|)
colours, each class has size at most two, and its (2k-1) sites imply
exactly one singleton class. For pairwise disjoint actual cliques
(O_1,dots,O_t) in the body, add receivers (q_i) that see every body
site outside (O_i). A non-anchor colour can be available at a receiver
only when its unique singleton site belongs to that receiver's omitted
clique. Thus **at least (t-1) actual receivers take anchor colours**,
without any of them seeing the entire body.

The same proof applies to the five-anchor Moser donor from #951.
The included **15/72 [36,36]** drawing uses its seven-site body, omits
three disjoint cliques of sizes 2,2,3, and draws an actual path across
the three receivers. At least two receivers take anchor colours in
every nine-colouring. The path remains a path, not a triangle; at most
one receiver may use the singleton body colour. No exact-ten
biplanar graph is claimed here.

An edge-saturation caution when combining these controls: sharing only
the K5 anchor set between copies of the Moser body, with three new
receivers per copy, costs 60 edges per ten new vertices even before
receiver comparisons. The global Euler slack is therefore at most eight
edges for the whole assembly. A longer chain alone does not buy more
comparison capacity; genuine overlap or a different forcing mechanism
is required.

Run `python -S verify.py` to replay ordinary nine-colourability,
the exact lower rank by the independence bound, and both spherical
edge partitions.
