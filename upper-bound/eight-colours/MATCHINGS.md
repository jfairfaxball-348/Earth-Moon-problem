# Hitting the marked sets with one matching

**Lemma.** Suppose $M=P\cup Q$ is partitioned into cliques of
sizes $p\le q\le5$ and has clique number seven. Write $m=p+q$,
$r=m-7$, and form the bipartite graph $J$ of missing cross pairs.
No seven-clique uses exactly four vertices of a side of size five.
Mark subsets of $M$ of sizes seven and eight, with repetitions
allowed. Require the following.

* No mark contains a seven-clique.
* A site $z$ occurs at most $9-d_M(z)$ times.
* A seven-set costs 14 and an eight-set costs 8. Total cost is at
  most the sum of $9-d_M(z)$ over $M$.

Then there is a matching of size $r$ in $J$ with an edge inside
every mark. These hypotheses hold in
[the application](PAIRS.md#4-meeting-all-tests-at-the-same-time)
by charging one mark per component of the first two types.

## Proof without computation

The minimum vertex cover of $J$ has size $r$, by taking complements
of cliques in $M$. Hence the maximum matching size is also $r$.
**Every minimum cover lies on just one side.** This is immediate
for $r\le1$. If $r=2$ the side sizes are four and five. A mixed
cover would remove just one vertex from the side of size five,
leaving four in the complementary seven-clique. If $r=3$ both
sides have size five and again a mixed cover removes just one
vertex of one side.

It follows that **every edge belongs to some maximum matching**.
Otherwise, after deleting both its endpoints the maximum matching
size would be at most $r-2$. A minimum cover there together with
the two endpoints would contradict the preceding paragraph.
Thus a single seven-set can be hit, since it contains an edge of
$J$. All eight-sets are hit by any maximum matching, since it
partitions $M$ into just seven pairs and singletons in total.

It remains to consider at least two seven-sets. Write $f=e(J)$.
The total budget is $m(10-m)+2f\le m(10-m)+10r\le30$. Thus
there are just two marks, and $m\ge9$ because their cost is 28.

* For $m=9$ we need $f\ge10$. All edges lie on a cover of size
  two, so $J$ consists of $K_{2,5}$ and two isolated vertices.
  Each mark has a vertex on the two-side, since it contains an
  edge. It also has at least three vertices on the five-side.
  If we can choose different two-side vertices in the two marks,
  pair these to different five-side vertices in the respective
  marks. Otherwise there is a common two-side vertex and a
  common five-side vertex, whose edge hits both. Use any other
  available partner for the second two-side vertex.
* For $m=10$ we need $f\ge14$. The graph is $K_{3,5}$ with at
  most one edge removed, plus two isolated vertices. These
  isolated vertices have zero budget, so each seven-set uses
  at least two vertices of the three-side and at least four
  of the five-side. Choose different three-side vertices in the
  respective marks. Each has at least three possible partners
  there, so choose distinct partners. The remaining three-side
  vertex has at least four neighbours and at most two have been
  used.

This proves the lemma.

## Two numerical cross-checks

The proof above supersedes the need for enumeration. The original
check and a separate implementation are retained as tests of the
exact constraints. Run with Python 3.10 or newer, assertions enabled,
from this directory.

~~~text
python -B -S pairs.py
python -B -S audit_pairs.py
~~~

[The first program](pairs.py) chooses a cover of size $r$,
putting its vertices first within each side. It sorts the rows
and columns outside the cover by their neighbourhoods in the
cover. Entries between cover vertices are free. It removes row
and column relabellings and checks for a size-$r$ matching.
For each remaining graph it constructs all maximum matchings and
intersects the sets of those hitting each mark, recursively adding
marks in nondecreasing order. It accounts for label multiplicity
by counting different sorted column tuples under row permutations,
then different orders of each column multiset.

[The second program](audit_pairs.py) generates all multisets of
adjacency columns without assuming a cover or identifying row
permutations. It checks the total weight $2^{pq}$ before filtering,
computes the clique number directly, and generates seven colour
groups by injecting selected left vertices into right vertices.
For each multiset of admissible marks it tests simultaneous
coverage directly.

The [first output](pairs.txt) and [second output](audit_pairs.txt)
agree on all labelled counts. A type preserves the two named
sides. Length zero counts just the labelled graphs. Positive
lengths count a labelled graph together with an unordered multiset
of that many marks.

| $p$ | $q$ | Types | Length 0 | Length 1 | Length 2 | Length 3 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 5 | 1 | 1 | 0 | 0 | 0 |
| 3 | 4 | 1 | 1 | 0 | 0 | 0 |
| 3 | 5 | 4 | 78 | 546 | 0 | 0 |
| 4 | 4 | 7 | 104 | 712 | 0 | 0 |
| 4 | 5 | 28 | 5206 | 218472 | 19416 | 0 |
| 5 | 5 | 160 | 332920 | 2120080 | 173700 | 180 |

All assertions pass on these 201 types and 338,310 labelled graphs.
Neither numerical check tests the graph-theoretic reductions that
produce the marks.
