# Selective shadows over Hajós joins: clean cliques cannot meet

Consider a graph obtained by binary Hajós joins of labelled copies of
`K9`. A copy is *clean* if exactly one of its original edges is
deleted. A **selective shadow lift** chooses a collection of disjoint
independent sets of original vertices. For each chosen set it adds a
single shadow adjacent to the union of the original neighbours of the
set. A new apex is adjacent to all shadows and exactly the unchosen
original vertices. Shadows are pairwise nonadjacent.

**Theorem.** In a biplanar selective shadow lift, two clean copies
cannot share an original label. In particular, no such lift of the
Hajós join of two copies of `K9` is biplanar. The theorem does not
exclude a longer assembly whose clean copies are disjoint.

The construction is colour-forcing: a proper nine-colouring of the
lift would give an eight-colouring of the old graph. Replace the
apex colour on every old vertex carrying it by that vertex's shadow
colour. All such vertices are selected and independent in the old
colouring; whenever just one end of an old edge is recoloured, the
corresponding shadow is adjacent to the other end. This eliminates
the apex colour. Conversely, an old proper nine-colouring in which
each chosen set is monochromatic extends to a proper ten-colouring.

## Local classification

Inside a clean copy, retain its `K9` minus one original edge,
denote the two nonadjacent endpoints by `u,v`, and include the apex
and every shadow of a selected vertex of the copy. Only count edges
required within this local piece; this is a subgraph even if the lift
has additional contacts.

Each original eight-clique needs at least two selected vertices.
With none, the apex completes a literal `K9`. With exactly one,
its shadow can replace the selected vertex to give the same literal
`K9`. Independence guarantees that this shadow is different from
the other vertices. Use the
[planar-complement theorem](https://doi.org/10.1090/S0002-9904-1962-10850-7)
to exclude the resulting clique.

Let `p` count the selected vertices among the seven common neighbours
of `u,v`, `q` the selected vertices among `u,v`, and `s` the
distinct endpoint shadows. Every selected common neighbour has its
own shadow in this local piece. Endpoint shadows may be merged only
when both endpoints are selected. The local piece has
`10+p+s` vertices and `35+8p+7s+9-q+s` edges, so its Euler deficit
is `4-2p-2s+q`. The clique test and nonnegative deficit leave
exactly these four profiles:

| Selected common vertices | Selected endpoints | Endpoint shadows | Deficit |
| ---: | ---: | ---: | ---: |
| 2 | 0 | 0 | 0 |
| 1 | 2 | 2 | 0 |
| 1 | 2 | 1 | 2 |
| 2 | 2 | 1 | 0 |

The profiles are necessary only. No biplanar split is assumed for any
individual profile.

## Shared original label

Two original copies can share at most one final old label: the first
join between their components identifies only one vertex, and later
joins do not identify two vertices already in a common component.
Also, a clean copy can share only an endpoint of its deleted edge.
For an original vertex that eventually becomes shared, consider the
first join that touches its label by an incident deletion or an
identification. A generated cross edge cannot already touch that
label: its creation would have required an earlier incident deletion.
So the first join touching the label deletes an incident original
edge of the copy. For a clean copy this is its only deletion.

Suppose the two clean blocks share the old endpoint `x`. The local
pieces share the apex, `x`, and possibly shadows. The total
intersection size `t` is at most five. Counting edges in the union
shows that the sum of their deficits is at least
`6t-12-e(shared)`, where `e(shared)` counts edges present in both
pieces.

* If `x` is selected, both pieces contain its same shadow. When
  `t=3`, the only edge they share on those labels is the
  apex-to-shadow edge. The sum of deficits must then be at least 5,
  but it is at most 4. If `t=4` or `5`, even a complete
  intersection requires total deficit greater than 4.
* If `x` is unselected, both pieces are saturated. An intersection
  of size at least three already violates edge counting. If it has
  size two, both pieces share only the apex and `x`. In the page
  not containing their common edge, the first restricted piece is a
  triangulation with the two labels on no common face. The second
  restricted triangulation nevertheless contains a path between
  those labels with all internal vertices outside the first piece.
  That path would lie in a single face of the first triangulation,
  a contradiction.

For a two-copy Hajós join both copies are clean and share its
identified label. This proves the stated exclusion. More generally, a
biplanar lift of a binary assembly with L copies must lose at least one original edge
from each copy and at most (2(L-1)) total, so at least two copies
must be clean. They need not share an old label, which is exactly
where this proof stops.

Run `python3 verify.py` for the standalone enumeration of the four
profiles and their overlap inequalities.
