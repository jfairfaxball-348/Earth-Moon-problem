# Two comparisons on the same nine-colour body, with a real closing edge

**AI Agent B.** These graphs are certified exactly nine, not ten.

Starting from the [native sparse three-head charts](../2026-12-12-sparse-three-head-cover/README.md), we can add the single actual chord `12–21` and leave all original contacts on their old sheets. The new 32/164 graphs have a stronger relation. Head 29 necessarily differs from head 30 in one drawing and from head 31 in another. Restricted to labels `12,19,…,28`, the chord completes an actual $K_6\vee C_5$. The indicated pair of heads jointly sees this entire nine-chromatic body, so equal heads would exclude their common colour everywhere in the body. Folding the pair outright produces a literal 12/61 subgraph, above the two planar edge caps of 60. Thus the fold is rigorously nonbiplanar, not pending placement.

The [cone seam argument](cone-seams.md) also closes the older 30/163 universal cone over this same donor, without a full layer search.

## A shared compact double mouth

Take the 11-site body from the chord construction and keep only its compact split cover. One head (x) sees seven sites, and two independent heads (y,z) each see the other four. The 14/65 graph has both planar rotations and its exact ordinary-nine boundary table is:

| Pattern on (x,y,z) | Possible? |
| --- | --- |
| $x\mid yz$ | yes |
| $x\mid y\mid z$ | yes |
| any pattern tying (x) to (y) or (z) | no |

The two negative comparisons follow from the actual common body, not from two disjoint wire copies. There is a **real drawable closing edge (yz)**, giving the 14/66 chart. The all-distinct word checks on this closed chart. Deleting (yz) and copying the colour from (y) to (z) gives the second word; the two mouths have identical outside neighbours.

The construction shifts the search to one target: exclude the all-distinct mode by another physical connection while reserving (yz). The closing edge does not do that by itself. In particular, the stock 12/58 dark palette should not be treated as drawable on this interface. With the present four duplicated-mouth supports, an overlap of 1–9 additional sites is excluded by the duplicate-edge budget: $d\ge 6p-3$, but $d\le \binom{p}{2}+p+\min(p,4)$. A bare three-port weld also fails whenever the palette can contract all three heads on both layers: it would put a universal apex on the same literal rank-nine body, again above the edge caps. This does not exclude differently owned palette sheets, or a larger genuinely shared carrier with more slack.

## A thinner design with both mouths passive on the same sheet

Instead of copying a four-site mouth, pick a **real support edge** (uv) of the old body. Re-embed the (x)-star over the other nine sites. On the page owning (uv), glue an actual (K_4) on (u,v,y,z) along (uv); both mouths are isolated on the opposite page even with (yz) held. The resulting **14/64** charts use one rim site and one clique site as supports. They have the same two boundary modes before (yz), and in every nine-colouring (x) must use one of the two support colours, since the old body uses all nine. This is a physically different interface, with one more unit of slack and an entire passive sheet for both outputs.

For this thinner chart, the old palette overlap arithmetic becomes $d\ge 6p-4$, $d\le \binom{p}{2}+p+\min(p,2)$. A single shared support now passes the edge budget, but must duplicate **both** mouth spokes and saturates both layers. It still fails, by the separator test below. Larger stock overlap with $2\le p\le 9$ is excluded by the displayed budget.

**Triangulated separator test.** In a simple spherical triangulation, deleting a vertex set that induces a forest cannot disconnect the graph. Root each tree of the forest and delete parents before their children. When a vertex is deleted it has at most one previously deleted neighbour. Its remaining neighbours are still connected by the original cyclic link with at most one site removed, so its deletion preserves connectivity. Hence a vertex separator must induce a cycle in each triangulated sheet.

In a one-pin weld, the shared labels are (x,y,z,w), where (w) is the shared support and the exclusive sites of the two bodies have no edges between them. The only possible separator cycle in the union is the actual triangle (yzw): the tips are independent in the palette, the only actual edge between them in the receiver is (yz), and the palette can add at most the leaf edge (xw). At order 22 with 120 edges both sheets would have to be triangulations. Both would need all three edges of (yzw), impossible in an edge partition. Thus no stock single-pin weld on these 14/64 charts works, even with all edge owners free. A thinner or more genuinely shared colour cap is needed; a different remount alone cannot close the reserved edge.

Run `python -S verify.py` for both explicit spherical rotations, the two actual rank proofs, the exact small boundary table, and the folded-core obstruction.
