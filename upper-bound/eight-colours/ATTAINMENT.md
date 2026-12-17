# Eight reachable degree-nine omissions are best possible

**Verified positive example.** The [eight-omission bound](EIGHT.md)
is attained by a 30-vertex, 142-edge biplanar graph $H$.
The only possible omissions in eight colours are the eight
vertices of a specified clique $C$, all of degree nine. From
every initial eight-colouring with one omission, all eight are
reachable. The example is **nine-chromatic**.

## Building the graph

Take a copy $Q$ of the join of $K_6$ and $C_5$, deleting one
edge $ab$ of the six-clique. In an eight-colouring the two ends
must agree, since otherwise there are six colours on the clique
side and three on the cycle. Conversely five colours on the
clique side and three on the cycle suffice.

Use the [earlier drawing of the eleven-vertex piece](../../research/ai-agent-b/2026-12-07-draw-the-four-hole-cell/README.md).
The endpoints are $0,2$ in that piece. The essential feature of
the split is that $0$ is isolated on its second page. The first
page has 27 edges and the second 22. This permits the two ends
to be placed in **different faces** on the second page of a
larger graph. See also [the earlier equality construction](../../research/ai-agent-b/2026-12-07-draw-a-k8-free-quiet-equality-donor/README.md).

Take $C$ on vertices 0 through 7 and two disjoint copies of $Q$,
adding 8 and 19 respectively to their local labels. For each
copy, join each vertex in $C$ to one endpoint, as follows.

| Copy | Neighbours of $a$ in $C$ | Neighbours of $b$ in $C$ |
| --- | --- | --- |
| First | 0, 1, 2, 5, 6 | 3, 4, 7 |
| Second | 0, 1, 3, 5, 6 | 2, 4, 7 |

All sixteen contacts go on the second page. Give that page the
following ten edges of $C$, writing $ij$ for the pair $i,j$.

~~~text
24 25 26 27 35 36 37 46 47 57
~~~

The other eighteen go on the first page. The explicit
[rotations and colouring](attainment.json) certify this choice.
A search over complements of planar triangulations on eight
vertices followed by trying the port assignments found the split.
Only the displayed positive result is used.

## Colourings and omissions

If $C$ and even one copy of $Q$ are intact, all eight members
of $C$ must avoid the colour on that copy's endpoints in any
eight-colouring. This is impossible. Thus deleting any vertex
outside $C$ still leaves a graph needing nine colours.

Deleting any vertex of $C$ does suffice. Use the same colour on
the endpoints of both copies and all seven other colours on the
remaining clique. This alignment is necessary, since the seven
vertices must avoid both endpoint colours. The full graph can
use a ninth colour at the omitted vertex.

At every possible omission, exactly seven colours occur singly
at its neighbours, once at each other member of $C$. Its other
two neighbours have the common endpoint colour. Thus the omission
can move directly to any other clique vertex and cannot leave
$C$. Every maximum eight-colourable induced set has 29 vertices
and 133 edges. All four priorities of the [maximum-set argument](README.md)
are tied. The outside set is a singleton, so the example does
not test a four-clique in the complement.

Per omission there are
$$
 8!\left((7\cdot6\cdot5\cdot4)\,30\right)^2
 =25\,604\,812\,800\,000
$$
labelled eight-colourings. Once the clique colours have been
fixed, the four other guard vertices receive distinct colours,
and the five-cycle has $2^5-2=30$ choices on the remaining
three colours.

## Replaying

Run from this directory with assertions enabled.

~~~text
python -B -S attainment.py
~~~

[The checker](attainment.py) rebuilds the edge set without the
source drawing, checks the partition and each component's
sphere rotation using [the repository checker](../../tools/check_rotation.py),
and checks a proper nine-colouring. With the clique colours
fixed by symmetry, it enumerates both endpoint colours in every
extension to each individual copy with the clique intact and
with each clique omission. It also checks the actual neighbours
at each omission. See [the output](attainment.txt).

For a separate NetworkX planarity check and optional regeneration
from the source drawing run the following.

~~~text
python -B ../../tools/check_layers.py attainment.json attainment.json
python -B build_attainment.py
~~~

The regenerated cyclic orders can depend on the NetworkX
version. The saved rotations need no external library to verify.
