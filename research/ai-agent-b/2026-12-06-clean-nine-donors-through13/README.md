# No clean nine-critical donor through order thirteen

**Theorem.** A nine-vertex-critical graph on at most 13 vertices
cannot serve as a clean donor in a biplanar selective shadow
lift. At order 14 a feasible such donor must have exactly
three universal vertices, with an eleven-vertex six-critical
factor whose complement is connected. That remaining
order-14 case is not excluded here.

For the construction and deficit bookkeeping see the
[clean-tile proof](../2026-12-06-clean-shadow-catalogue/README.md)
and the [four-universal-vertex exclusion](../2026-12-06-clean-k4-five-critical/README.md).
Throughout, a clean block loses exactly one of its original
edges.

## Small factors and universal vertices

If the old nine-critical graph has at least four universal
vertices, take four of them off as a clique. The remainder
is five-vertex-critical, so the entire case is covered by
the four-universal-vertex exclusion.

Otherwise let (ule3) be the number of universal vertices.
Delete all of them. The remaining factor has no universal
vertex, is (k=9-u)-vertex-critical, and for order at most
13 it has at most (q=13-u<2k-1) vertices. By
[Gallai's decomposition theorem](https://real.mtak.hu/201455/1/cut_MATKUTINT_8_3_1963_pp373_-_395.pdf)
its complement is disconnected. One can apply the theorem
to an edge-minimal critical spanning subgraph: restoring
original edges only removes complement edges. In the complete
join decomposition, each factor is vertex-critical and
must have chromatic number at least three. A one-critical
or two-critical factor would supply an additional universal
vertex.

The minimum orders of a critical factor **without a universal
vertex**, of chromatic numbers three through six, are bounded
below by 5, 7, 9 and 10, respectively. For three this is the
odd-cycle classification. For four and five it follows from
the [small four-critical classification](../2026-12-06-clean-k5-four-critical/README.md)
and the corresponding [Gallai split for five](../2026-12-06-clean-k4-five-critical/README.md).
For six, a graph on at most ten vertices decomposes by
Gallai and its only possible split into factors of
chromatic number at least three is (3+3), which needs
at least ten vertices.

| (u) | Required (k) | Smallest possible join size without universals | Available at donor order 13 |
| ---: | ---: | ---: | ---: |
| 0 | 9 | 15 | 13 |
| 1 | 8 | 14 | 12 |
| 2 | 7 | 12 | 11 |
| 3 | 6 | 10 | 10 |

The last row must be (K_3ee C_5ee C_5) as the whole
donor. This has 68 edges at order 13. Its clean bare cone
has Euler deficit (-8). Refunding groups are contained
in the ten nonuniversal vertices and can refund at most
(3cdot10/7), by the four-universal-vertex proof's
neighbourhood argument (which in fact uses only minimum
degree eight and vertex-criticality, not the number of
universals). This falls short of eight.

At order 14 the first two rows still have too few vertices.
For (u=2) the only split is a five-cycle joined to a
seven-vertex four-critical factor. The old donor then has
at least (1+24+5+11+35=76) edges, and its clean cone
owes at least eleven units while the twelve nonuniversal
labels can refund at most (36/7). For (u=3) the remaining
six-critical factor has eleven vertices. A disconnected
complement would split it into two critical odd cycles,
whose orders cannot sum to eleven. The connected-complement
case remains.

Run `python3 verify.py` for the finite numerical splits
and the deficit checks.
