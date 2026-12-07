# Mission 012 — overlapping matching frames: a general obstruction

7 December 2026. Continuation of Mission 011 (28b5614472adfff215768a90b592310a4ee96bd6). No certified ten-chromatic biplanar graph; interval 9 <= chi_2 <= 12 unchanged.

## Theorem: three missing matching edges with three bad cones are impossible, even with arbitrary donor overlaps

Let F be K10 minus a matching M of t missing edges. For each missing pair ab there is a donor D_ab disjoint from the frame, with every donor vertex adjacent to a or b (possibly both). Different donors MAY overlap arbitrarily outside the frame. Call a donor bad if its cone K1 join D_ab is nonbiplanar. For t=3 a biplanar full graph can have at most two bad donors; for arbitrary t the proof gives at most four.

Proof:
1. In a putative partition into planar pages P,Q, restrict each page to one gadget, consisting of the donor and its terminal attachments. Identifying the terminals a,b in both pages, and removing duplicates, would cover the donor cone. For a bad donor there is therefore a page in which this identification is nonplanar; choose such a page and call it the bad page of this donor.
2. In its bad page the gadget must have an a-b path (identifying vertices in distinct components preserves planarity). In that page the frame alone cannot have an a-b path either: contracting an external frame path in the full planar page identifies a,b while preserving every donor edge and attachment after identification. Restricting to the quotient gadget would then prove planarity, contradiction.
3. If two distinct bad donors choose different pages, contract one gadget path in each of its own pages to restore the two missing frame edges. Delete all nonframe labels in both pages afterwards. The two contractions need NOT agree on discarded donor labels, even when the paths overlap. This gives a biplanar graph on the original ten frame vertices with two missing matching edges restored. For t=3 this contains K9, but for general t>3 this last implication is not automatic. Accordingly the general t argument below uses a refined count rather than assuming that filling any two suffices.
4. In fact every frame page has a component of order >=8. Otherwise there is a union of components of size k in [3,7] (if all components have size <=2, combine until size >=3). All frame edges across this cut belong to the other page. There are at least k(10-k)-min(k,10-k) >=18 cross edges, which is impossible in a planar bipartite graph on ten vertices (bound 16).
5. In each page at most two matching pairs can have separated endpoints because each such pair has a distinct endpoint outside the component of order >=8. If at least three bad donors exist, their bad pages cannot all coincide. For t=3, step 3 gives the contradiction immediately. For t>=4, the counting argument in steps 1,2,4 implies at most four bad donors, not at most two without a further argument.

**Precise proved scope:** the 3-missing-edge matching frame cannot be biplanar if all three donor cones are nonbiplanar, with arbitrary overlaps. For a matching of size 4 or 5, the bad-page argument gives at most four bad donors; in particular a size-5 matching frame with five bad donors is impossible. No closure of the overlapping size-4 matching case is claimed here. This corrects the stronger provisional conjecture that two bad donors in opposite pages automatically contradict every matching size.

The 41/225 common-core graph, 40/225 triangle-overlap variant and every other 3-matching construction with three Sulanke donors or Agent B 20/98 donors are thus NOT BIPLANAR regardless of how the donors overlap (provided the donor subgraphs and all terminal coverage premises are retained). This does not exclude the agents' other architectures or their physical lifts. The cone edge counts from Mission 011 certify the badness of these donors.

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
