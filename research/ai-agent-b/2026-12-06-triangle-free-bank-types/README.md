# Two twin types per bank suffice for triangle-free obstructions

Let G be a full clique expansion of a quotient: each vertex of the
quotient is a clique bank, and each quotient edge is a full join.
An overfull triangle-free subgraph is a literal subgraph F with
|E(F)| > 4|V(F)|−8. Its two putative planar pages would both
be triangle-free and would violate their combined Euler bound.

**Theorem.** If G has an overfull triangle-free subgraph, it has one
using entire banks, in which each used bank is divided into at most
two independent twin classes. Two classes in the same bank are
completely joined. All edges between any two classes are present
or all are absent. Conversely a violating type graph of this form
expands to a literal overfull triangle-free subgraph of G.

For the first part choose a violating subgraph of minimum order.
It has minimum degree at least five: deleting a vertex of degree at
most four preserves the strict excess inequality. The small-order
exception cannot occur, since a triangle-free graph on at most 13
vertices has at most floor(v²/4) edges and cannot be a violating
subgraph with at least three vertices. If a bank has one present
vertex v, add every omitted vertex of that bank as an independent
copy of v, adjacent to the existing neighbours of v in F. These
neighbours are independent, and the edges are permitted by the full
joins (or the bank clique). Each copy gains at least five edges
for one new vertex, so the completion remains overfull.

For this fixed union of whole banks, maximize the number of edges of
a triangle-free subgraph, and among maximizers maximize the sum of
squared twin-class sizes within banks. If two nonadjacent vertices
in the same bank have different open-neighbourhood classes A and B,
there are no edges between their two classes. Replace all vertices
of A by copies of a vertex of B, or vice versa. This preserves
triangle-freeness and allowed host edges. Maximality of the edge
count first forces the two classes to have equal vertex degree.
The replacement therefore preserves the edge count, merges A and B,
and does not split any other class: two old twins had the same
adjacencies both to A and to B. The squared-size potential strictly
increases, a contradiction. Distinct classes within a bank are thus
pairwise completely joined, so there can be at most two, or there
would be a triangle. The converse follows by replacing each type by
an independent set of the indicated size.

The implementation chooses each bank absent, unsplit, or split
into two nonempty complementary sizes. It places an edge variable
on each permitted type pair and forbids all type triangles.
A selected edge contributes the product of its type sizes.
For n original vertices, impose selected order at least 14 and
```
sum(selected edge products) + 4 sum(omitted bank orders) ≥ 4n−7.
```
All weighted sums use exact binary addition. A decoded solution is
then checked on literal vertex labels. UNKNOWN still means budget,
not absence. The reduction only detects triangle-free density
obstructions; passing it is not a two-page geometry certificate.

### Application to the three protected adjacent-hub leads

| Lead order | Vertices in stronger obstruction | Edges | Two-page cap | Necessary old-edge deletions |
|---:|---:|---:|---:|---:|
| 31 | 20 | 77 | 72 | at least 5 |
| 33 | 20 | 77 | 72 | at least 5 |
| 42 | 37 | 153 | 140 | at least 13 |

These are actual literal certificates, not upper-bound estimates.
Adding edges cannot destroy a literal subgraph, so the deletion
lower bounds apply even with arbitrary insertions. Every edge of
each new obstruction also has a checked nine-colouring on deletion
from its original lead, strengthening the
[protected-contact checkpoint](../2026-12-06-two-hub-essential-density/README.md).

Run `python verify.py` with the standard library to verify the
three examples, their type structure and essential edge palettes.
With python-sat installed, `python solve_model.py --controls`
compares the reduced formulation with ordinary full-vertex triangle
SAT on 505 fixed-bank cases.
