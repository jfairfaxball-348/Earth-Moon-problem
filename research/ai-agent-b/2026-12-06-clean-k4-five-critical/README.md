# Clean donors with four universal vertices and a five-critical factor

**Theorem.** A clean donor (K_4ee H), with (H) an arbitrary
five-vertex-critical graph, cannot occur in a biplanar selective
shadow lift. Thus these donors can also be allowed as leaves in
the [binary mixed-Hajós exclusion](../2026-12-06-clean-shadow-catalogue/README.md).

Let (q=|V(H)|) and (m=|E(H)|). After one original edge is
deleted, the bare cone of the complete join has Euler deficit
(9+q-m). A selected independent group (S) refunds
(|S|+5-|N(S)|) units when this is positive. All refunding groups
lie in (H): a universal vertex can be independent of at most
one other old vertex after one deletion.

## Stronger bound for grouped refunds

In a vertex-critical graph two nonadjacent vertices cannot have
nested neighbourhoods. Otherwise delete the smaller one, colour
the remainder with one fewer colour, and give it the other's
colour. For an independent group of size at least four in the
clean join, at least two vertices are unaffected by the deleted
edge. Each had degree at least eight before deletion and their
old neighbourhoods are unequal. Their union therefore has at
least nine vertices. A group of size (sge4) refunds at most
(s-4). Groups of size below four refund nothing, by the
minimum-degree argument in the
[four-critical factor proof](../2026-12-06-clean-k5-four-critical/README.md).

The bipartite two-page edge budget gives an additional bound
of three units per group: since at most two vertices lost a
degree, (8s-2le4(s+|N(S)|)-8). Thus the total possible
refund is at most (3q/7). To refund (r) integral units
requires at least (r+4lceil r/3
ceil) old labels.

The [Kostochka–Yancey bound](https://arxiv.org/abs/1209.1050)
is (mgelceil(18q-10)/8
ceil). For (qge13) this is
greater than (9+q+3q/7); the deficit cannot be paid.

For (qge8), any independent group in the factor after one
edge deletion has size at most (q-5). Indeed, a putative
group of size (q-4ge4) or larger has at least two vertices
untouched by the deletion. They both had degree at least four
in (H), but at most four vertices outside that group are
available as neighbours. Equality would make their original
neighbourhoods identical, contradicting the criticality of (H);
fewer than four outside is already impossible. This argument
also applies if the deleted edge is outside (H).

| Factor order | Minimum old (m) | Maximum refund | Largest payable (m) |
| ---: | ---: | ---: | ---: |
| 9 | 19 | 0 | 18 |
| 10 | 22 | 2 | 21 |
| 11 | 24 | 3 | 23 |
| 12 | 26 | 4 | 25 |

For example, at order ten a group has at most five vertices
and thus refunds at most one; at most two such groups are
disjoint. These inequalities close every row.

## The orders below nine

By [Gallai's decomposition theorem](https://real.mtak.hu/201455/1/cut_MATKUTINT_8_3_1963_pp373_-_395.pdf),
a (k)-critical graph with fewer than (2k-1) vertices has
disconnected complement. For a vertex-critical graph, first take
a minimally edge-critical spanning subgraph; deleting complement
edges on restoring the original graph cannot connect its complement.
Each join factor is itself critical,
since a failure of vertex-criticality in one would persist in
the join. For (k=5), group the factors into a join of
chromatic numbers (1+4) or (2+3). A one-critical graph
is one vertex, a two-critical graph one edge, and the
three-critical graphs are odd cycles. The
[four-critical finite replay](../2026-12-06-clean-k5-four-critical/README.md)
covers the four-critical factors needed here.

* (q=5) gives (H=K_5), hence the whole old donor is (K_9).
  There is no factor at (q=6).
* (q=7) gives only (K_2ee C_5), so the whole donor is the
  already excluded Sulanke graph.
* At (q=8), a (2+3) split would need a six-vertex critical
  odd cycle, impossible. The (1+4) split has at least
  (7+11=18) edges, but no group can refund anything and
  the payable count is only 17.

Run `python3 verify.py` for a standalone audit of the numerical
bounds and the four residual rows.
