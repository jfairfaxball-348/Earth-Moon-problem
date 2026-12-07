# Mission 012 — overlapping matching frames: a general obstruction

7 December 2026. Continuation of Mission 011 (28b5614472adfff215768a90b592310a4ee96bd6). No certified ten-chromatic biplanar graph; interval 9 <= chi_2 <= 12 unchanged.

## Theorem: at most two bad matching gadgets, even with arbitrary donor overlaps

Let F be K10 minus a matching M of t missing edges. For each missing pair ab there is a donor D_ab disjoint from the frame, with every donor vertex adjacent to a or b (possibly both). Different donors MAY overlap arbitrarily outside the frame. Call a donor bad if its cone K1 join D_ab is nonbiplanar. If the full graph is biplanar, at most two donors can be bad, for every t <= 5.

Proof:
1. In a putative partition into planar pages P,Q, restrict each page to one gadget, consisting of the donor and its terminal attachments. Identifying the terminals a,b in both pages, and removing duplicates, would cover the donor cone. For a bad donor there is therefore a page in which this identification is nonplanar; call it a bad page of this donor.
2. In its bad page the gadget must have an a-b path (identifying vertices in distinct components preserves planarity). In that page the frame alone cannot have an a-b path either: contracting an external frame path in the full planar page identifies a,b while preserving every donor edge and attachment after identification. Restricting to the quotient gadget would then prove planarity, contradiction.
3. Every frame page has a component of order >=8. Otherwise there is a union of components of size k in [3,7] (if all components have size <=2, combine until size >=3). All frame edges across this cut belong to the other page. There are at least k(10-k)-min(k,10-k) >=18 cross edges, impossible in a planar bipartite graph on ten vertices (bound 16).
4. At most two distinct missing matching pairs can have endpoints separated in one or both frame pages. To see this, choose one page P and its component C of order >=8. If |C|=10, no pair is separated in P, and at most two are separated in Q by step 3. If |C|=9, its sole outside vertex u can separate at most one matching pair in P. In Q, the forced cross edges from u form a star spanning at least nine vertices, so at most one matching pair is separated in Q. Finally if |C|=8, there are two outside vertices u,v. Each has at least seven neighbours in C, all joined by Q cross edges. These two neighbour sets intersect, and their union is C because the missing edges form a matching (no vertex in C can be nonadjacent to both u and v). Thus Q is connected on all ten vertices, and only the at most two pairs separated in P count.
5. Every bad donor must correspond to a separated pair by step 2; step 4 gives at most two. QED.

**Scope:** for every matching size t>=3, at least t-2 of the donor cones must be biplanar in a successful full graph. If the donors are nine-chromatic, any such cone is itself an Earth–Moon witness. The theorem is independent of the donor overlap pattern. The earlier provisional proof used opposite-page path contraction, which directly closes t=3 but does not alone justify t=4 or t=5; the component/star argument above supplies the missing general step.

The 41/225 common-core graph, 40/225 triangle-overlap variant and all matching constructions with at least three Sulanke or Agent B 20/98 donors are thus NOT BIPLANAR, regardless of how the donors overlap (provided the donor subgraphs and all terminal coverage premises are retained). This does not exclude the agents' other architectures or their physical lifts. The cone edge counts from Mission 011 certify the badness of these donors.

## Bounded computational receipts (before the proof)

The 41/225 target was reloaded from Mission 011. An additional necessary constraint for the 3-matching case is that all three same-page donor paths use the same page and, for common-core overlap, none avoids the common core in either page. A Boost planarity-guided search enforcing this, 12 s seeds 101,102 and 16 s warm restarts 104,105, reached 217/225 (104+113 on seed102). NetworkX independently checked both pages and all path constraints. No improvement over Mission 011. The new theorem supersedes this search. Separate 13/61 modules with virtual terminal-core spokes and the corresponding separation constraints stalled at 59/61 in two 10 s trials; no local exclusion was inferred. The small 11/48 frame with six virtual spokes in a single page was split 24+24, proving that the star scaffold alone did not give the exclusion.

## Screen alternative frames before attaching donors

For any frame F=K10-H, every missing edge ab supplied by a bad donor must have its terminals separated in at least one of the frame pages (proof steps 1-2). For any proposed component partition p of the first frame page, all F edges crossing its blocks are forced into the other page. If these forced edges are nonplanar, reject p. If any missing edge has endpoints in one p block AND connected by the forced other-page edges, reject p. This is a necessary test; passing is not a certificate of a complete split.

Enumerated all 115,975 set partitions of ten labels (excluding the one-block partition by page symmetry). For H a cycle on k vertices, the counts passing the screen were:

| k | partitions surviving |
|---|---:|
| 3 | 6 |
| 4 | 8 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 5 |
| 9 | 0 |
| 10 | 0 |

The C5,C6,C7,C9,C10 frame architectures with bad cones on every missing edge are excluded by this finite enumeration, independently of donor overlaps. The C8 frame has an actual planar split satisfying the separation condition, 18+19 edges. This is a positive result ONLY for the frame, not an exact-ten graph. The C3,C4 cases were not fully investigated.

For C8 the five passing partitions (canonical component labels) are:
(0,1,0,1,0,1,0,1,0,0)
(0,1,0,1,0,1,0,1,1,1)
(0,1,0,1,0,1,0,1,2,2)
(0,1,0,2,0,1,0,2,0,0)
(0,1,2,1,0,1,2,1,1,1).
In all five the forced second page is connected. Thus all eight bad donor paths must occur in the first page. A stronger optional scaffold with one shared core joined to all eight cycle vertices in the first page fails in all five partitions. Up to cycle symmetry there are three cases: 4+6 (401,698 subsets tested with 3..8 edges moved to Q; lower bound 3 from K6 planarity, upper 8 by Euler), 4+4+2 (one subset), 6+2+2 (3,214 subsets). The first case was tested using Boost planarity, the last two using NetworkX. This excludes the all-eight-spokes scaffold, not arbitrary overlapping C8 gadgets. Any further C8 construction must avoid assuming all eight virtual spokes can be put on the same page.

## Reproduce the component screen and positive frame split

Python 3 + NetworkX. This is the exact screen run in this session.

```python
import networkx as nx,itertools as I
N=10
U=set(I.combinations(range(N),2))
def parts(n):
    def rec(a,k):
        if len(a)==n:
            yield a
            return
        for i in range(k+1):
            yield from rec(a+(i,),max(k,i+1))
    yield from rec((0,),1)
P=list(parts(N))
assert len(P)==115975
for k,expected in zip(range(3,11),(6,8,0,0,0,5,0,0)):
    H={tuple(sorted((i,(i+1)%k))) for i in range(k)}
    F=U-H
    num=0
    for p in P:
        if max(p)==0:continue
        cross=[(a,b) for a,b in F if p[a]!=p[b]]
        if len(cross)>24:continue
        q=list(range(N))
        def find(x):
            while q[x]!=x:x=q[x]
            return x
        for a,b in cross:q[find(a)]=find(b)
        if any(p[a]==p[b] and find(a)==find(b) for a,b in H):continue
        G=nx.Graph();G.add_nodes_from(range(N));G.add_edges_from(cross)
        if not nx.check_planarity(G)[0]:continue
        num+=1
    assert num==expected
    print(k,num)
H={tuple(sorted((i,(i+1)%8))) for i in range(8)}
F=U-H
A={(0,2),(0,4),(0,6),(1,3),(1,5),(1,7),(2,4),(2,6),(3,5),(3,7),(3,9),(4,6),(5,7),(5,8),(5,9),(7,8),(7,9),(8,9)}
B=F-A
assert len(A)==18 and len(B)==19 and A<=F
G=nx.Graph();G.add_nodes_from(range(10));G.add_edges_from(A)
assert nx.check_planarity(G)[0] and nx.check_planarity(nx.Graph(list(B)))[0]
assert all(not nx.has_path(G,a,b) for a,b in H)
print("C8 frame split",sorted(A),sorted(B))
```

Next: prioritize constructions that are not merely independent inequality gadgets on dense ten-vertex frames. Agent B #550 uses two genuine shared private sites in a different probe architecture, exact 54/309, original split UNKNOWN. It is not covered by this theorem. Avoid claiming that passing the C8 frame screen makes its full donor assembly promising without further positive geometry.
