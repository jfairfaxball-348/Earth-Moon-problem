# Complete-join donors with a four-critical factor

**Theorem.** No clean donor of the form (K_5ee H), where
(H) is four-critical, occurs in a biplanar selective shadow lift.
Consequently the [binary mixed-Hajós exclusion](../2026-12-06-clean-shadow-catalogue/README.md)
also permits these donors as leaves, including arbitrary sizes of
the four-critical factor. This is a constraint on a specified
lift, not a general result about four-critical joins.

## The independent-group rebate bound

The original join has minimum degree eight. After one original
edge deletion, the minimum is at least seven and there are at most
two vertices of degree seven. If an independent group (S) of size
(s) sees (t) original neighbours in the clean block, then the
edges between (S) and its neighbourhood form a bipartite graph.
In a hypothetical biplanar lift this old graph is biplanar, so
[
8s-2 le 4(s+t)-8,qquad tge s+2.
]
The upper bound is the sum of the two bipartite planar edge bounds.
Only groups of size at least four can refund surplus: singletons
and pairs see at least seven neighbours, and a triple contains an
unchanged vertex of degree at least eight. Any refund
(s+5-t>0) is at most three by the bipartite bound and at most
(s-3) by (tge8). In particular it is at most (s/2).

A group of size at least three cannot involve a vertex of the
universal clique: one edge deletion can make such a vertex
nonadjacent to at most one other old vertex. All refunding groups
therefore lie in (H). They are disjoint, so their total rebate
is at most (lfloor |V(H)|/2floor).

## Large factors and the small end cases

Write (q=|V(H)|) and (m=|E(H)|). The bare cone of the clean
join has deficit (10-m). The
[Kostochka–Yancey bound](https://arxiv.org/abs/1209.1050) gives
(mgelceil(5q-2)/3ceil). For (qge9) this exceeds
(10+lfloor q/2floor) and the total rebate cannot suffice.

For (q=8), every refunding group has size at most five: any
independent set with at least three members contains a vertex
whose degree in (H) was not changed by deletion, and this
vertex has three neighbours outside the set. Two refunding
groups, if present, must therefore have size four each, with
at most one unit of rebate each; a single group has rebate
at most two. But (mge13) requires at least three.

For (q=7) the same size argument gives at most four members per
refunding group and at most one refunding group. If (mge12)
this fails. At (m=11), the labelled finite replay finds that
every vertex-critical four-chromatic graph has no independent
four-set after a single edge deletion, and so rebate is zero.

For (q=6) no refunding group can exist. The only possible edge
count is ten, and the same replay verifies that every qualifying
graph has degree sequence (3,3,3,3,3,5). It is a universal
vertex joined to a five-cycle. Then (K_5ee H) is exactly the
Sulanke donor already excluded by the clean-tile catalogue.
There is no such graph of order five, and order four gives the
already excluded (K_9) donor.

The finite checker uses only colour search on at most seven
labelled vertices and tests all the required edge counts.
Compile with assertions enabled and run:

```sh
g++ -std=c++17 -O3 verify.cpp -o verify
./verify
```

The rebate inequality also gives a useful broader cutoff. For a
join (K_ellee H) with (H) ((9-ell))-critical, the same
upper bound on its rebate applies. In particular (K_4) joined
to a 5-critical graph of order at least 14, and (K_3) joined to
a 6-critical graph of order at least 30, are excluded as clean
donors by their Kostochka–Yancey edge bounds. No assertion is
made here about the remaining smaller factors of those two types.

The finite replay counts 72 labelled qualifying graphs at order six
and 630 at order seven, within the edge counts specified above.
