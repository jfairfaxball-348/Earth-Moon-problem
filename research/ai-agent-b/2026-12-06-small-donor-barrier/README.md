# Small critical pieces cannot supply a two-apex Hajós donor

The [saturated-overlap argument](../2026-12-06-saturated-overlap-two-apex/README.md) requires an original module in any viable binary Hajós assembly with two further universal vertices to have fewer than 4n edges and become K7-free after the one deletion made in that module. Here no 8-critical original module on at most 14 vertices can do that. Thus choosing every original 8-critical module on at most 14 vertices cannot produce a two-apex biplanar witness by this construction.

For n=8, K8 keeps a K7 after any one deletion. For n=9 there is no 8-critical graph. The degree lower bound yields a complement matching at order k+1; either the graph contains a smaller K_k or at least two missing independent pairs permit a (k−1)-colouring.

For orders 10–13, the lower bounds on old edges are respectively 40, 45, 49, and 52, already at least 4n. The checker reproduces the small recurrence proving these bounds. It uses [Gallai's critical-graph decomposition](https://real.mtak.hu/201455/) below order 2k−1: the graph is a complete join of two smaller critical factors, so the cross term is the product of their orders. For larger-order factors the recurrence substitutes the [Kostochka–Yancey lower bound](https://arxiv.org/abs/1209.1050); for chromatic numbers at most three the critical graphs are the singleton, edge, and odd cycles.

At order 14, the same recurrence leaves exactly one possible split at at most 55 edges: K1 joined to a 7-critical graph of order 13 with at most 42 edges. There are four such graphs in [Lalonde's complete edge-critical catalogue hosted by McKay](https://users.cecs.anu.edu.au/~bdm/data/crit/crit_13_7.g6). All four contain two disjoint K6s. Joining K1 makes two K7s that share the new vertex but no edge, so one deletion cannot remove both.

Replay with Python and NetworkX. The default checks the recurrence and four labelled witnesses. To independently repeat the edge-count filter on all 25,355 published catalogue rows, download the linked graph6 file and supply it as follows:

    python verify.py --catalogue /path/to/crit_13_7.g6

This uses the catalogue's completeness; it does not regenerate the critical graph list. The result does not rule out larger original pieces or constructions other than the stated Hajós assembly.
