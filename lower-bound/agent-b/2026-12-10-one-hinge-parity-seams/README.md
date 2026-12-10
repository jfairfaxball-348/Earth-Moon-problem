# One-hinge seams can route, but not erase, odd parity

This follows the [cyclic repeated-hue banks](../2026-12-10-cyclic-repeated-hue-banks/README.md). We want a native cup whose nine-colour rule is that the hub colour occurs at one end of an actual connector edge. Adjacent cups identify that hub and their common connector, and may now also identify a third old site, the hinge. The two ends of each connector edge have distinct colours, so an odd ring of such local rules has no nine-colouring.

## A local planar gluing lemma

Let two planar subgraphs of a common plane graph meet only in the two terminals `(x,p)` and one possible hinge `h`, and suppose `xp` is absent. Then `xp` is addable (in some embedding) in at least one of the two subgraphs.

If one subgraph disconnects `(x,p)`, add the edge there. If either has an `(x,p)` path avoiding `h`, contract that path onto `xp` in the other subgraph, where all internal vertices of the path are private to the first. In the remaining case both subgraphs connect `(x,p)` only through `h`. A path from `x` through `h` to `p` in one then allows both legs `xh,hp` to be added to the other by contraction of its private interiors. In this augmented planar graph the legs are in different branches at `h`. Embed the two branches with the two legs consecutive on a common face and add `xp` there. Dropping any added legs proves the claim. If there is no hinge, only the first two cases are needed.

## What to build

Apply the lemma separately on both sheets. With no local ten-colour completion, each cup can supply at most two seam-sheet availabilities: supplying its two different seams on opposite sheets already gives a witness from that cup. At least two availabilities per seam are required by the lemma, so each cup supplies exactly two and there is no duplication. If any cup supplies both seams on one sheet, its neighbours must supply both on the other sheet. Alternation is impossible around an odd cycle. Otherwise all cups must have the same direction: one seam addable on both sheets and one seam sealed on both sheets.

The open side now need **not** be disconnected. The necessary separation on each sheet is that its two terminals disconnect **after deleting the shared hinge**: any path avoiding the hinge would force availability on the other cup's sealed side. This is not sufficient by itself to compose an entire ring. In a fixed sheet embedding of that sealed side, reserve space for the two hinge legs at the two terminals, not for the unavailable terminal-to-terminal edge. For a 12-vertex 59-edge Sulanke cup, each sheet has at least 29 edges, whereas a disconnected graph or a graph with a cut vertex on 12 vertices has at most 28. Thus the dense cup cannot realise this aperture. Do not search for a seam that is sealed on both sides of the same sheet: a single extra shared site cannot realise it. The counting proof allows larger overlap only if its implications are proved separately; two extra shared sites are not covered.

**Native directional seam control, 13 vertices and 28 edges.** The seal is a triangular bipyramid with nonadjacent apices `(x,p)`, with `h` a vertex of the equatorial triangle. On the other sheet use a fresh equator except for `h`, and subdivide `xh` and `hp` to make the layers disjoint. Adding `xp` creates `K5`, or a subdivision of `K5`, in each local seal. Draw a matching open cap as separate two-edge paths parallel to the two hinge legs on each sheet. The cap has an `(x,p)` path on both sheets, but none after removal of `h`. Thus both partial charts really can coexist on both layers despite the sealed direct seam. This is a geometric control, not a colour lock; it is four-colourable.

```python
# Replays the control with NetworkX. Vertex labels x,p,h = 0,1,2.
from itertools import combinations, pairwise
import networkx as nx

def edge(u, v):
    return tuple(sorted((u, v)))

def bipyramid(a, b):
    equator = (2, a, b)
    return set(combinations(equator, 2)) | {edge(t,v) for t in (0,1) for v in equator}

seal = [bipyramid(3,4), bipyramid(5,6)]
for t, z in [(0,7), (1,8)]:
    seal[1].remove(edge(t,2))
    seal[1].update([edge(t,z), edge(z,2)])
cap = [{edge(a,b) for a,b in pairwise(w)}
       for w in ((0,9,2,10,1), (0,11,2,12,1))]
pages = [seal[i] | cap[i] for i in range(2)]
assert (len(pages[0]), len(pages[1])) == (13,15)
assert not pages[0] & pages[1]
colour = [3,3,0,1,2,1,2,1,1,1,1,1,1]
for i in range(2):
    assert nx.check_planarity(nx.Graph(pages[i]))[0]
    assert not nx.check_planarity(nx.Graph(seal[i] | {(0,1)}))[0]
    assert nx.check_planarity(nx.Graph(cap[i] | {(0,1)}))[0]
    D = nx.Graph(cap[i])
    assert nx.has_path(D,0,1)
    D.remove_node(2)
    assert not nx.has_path(D,0,1)
    assert all(colour[u] != colour[v] for u,v in pages[i])
```

This feasibility control isolates the task for the palette cells: combine a real directional hinge aperture with a graph-level rule forcing the hub to match one of two adjacent, original connector vertices. In particular, the genuine shared sites and twin-hue destinations from Agent A's rigid banks are useful ingredients; identifying hue labels is not a substitute for the hinge.

## Two real hinges are enough to evade the lemma

There is a native **20-vertex, 44-edge** control with two subgraphs intersecting in precisely four vertices: the terminals x,p and the two hinges h,j. Neither subgraph admits xp on **either** sheet, even though their union is planar on each sheet. This is the first hinge count that can remove the availability requirement outright.

On one sheet take six length-two paths from h to j with middle vertices in circular order x,u,s,p,t,v. Add x-u, x-v, p-s, p-t. Each new edge joins consecutive paths, so can be drawn in its intervening face. Put the paths through x,p,u,v and the two x edges in the first cap; put the paths through x,p,s,t and the two p edges in the second. The two copies of each edge at x,p are the same real edge. Adding xp to the first cap creates a K3,3 between {h,j,x} and {p,u,v}; likewise in the second cap between {h,j,p} and {x,s,t}. On the second sheet repeat with four fresh private middle vertices, and replace each of the four old shared edges by two parallel length-two paths, one with a private midpoint from each cap. These subdivisions preserve the seals, and the two sheets are edge-disjoint. Each cap really shares only x,p,h,j with the other across the entire two-sheet graph.

```python
# Uses edge() and NetworkX from the previous block.
def opposing_caps(private, counter):
    A = {edge(b, w) for b in (2,3) for w in (0,1,*private[:2])}
    A |= {edge(0,w) for w in private[:2]}
    B = {edge(b, w) for b in (2,3) for w in (0,1,*private[2:])}
    B |= {edge(1,w) for w in private[2:]}
    if counter is not None:
        for Q in (A,B):
            for a,b in [(0,2),(0,3),(1,2),(1,3)]:
                z = next(counter)
                Q.remove(edge(a,b))
                Q.update((edge(a,z),edge(b,z)))
    return A,B

sheets = [opposing_caps((4,5,6,7), None),
          opposing_caps((8,9,10,11), iter(range(12,20)))]
P = [A|B for A,B in sheets]
assert [len(q) for q in P] == [16,28]
assert not P[0] & P[1]
for A,B in sheets:
    assert nx.check_planarity(nx.Graph(A|B))[0]
    assert all(not nx.check_planarity(nx.Graph(Q | {(0,1)}))[0] for Q in (A,B))
old = [set(nx.Graph(sheets[0][i] | sheets[1][i])) for i in range(2)]
assert (old[0] & old[1]) == {0,1,2,3}
```

This control has no nine-colour forcing. Its use is to give a concrete native two-hinge carrier around which to design new palette constraints. In particular it makes a different next step possible: retain both sealed sides and attach through four original vertices, instead of trying to make a dense near-apex open on both sheets.
