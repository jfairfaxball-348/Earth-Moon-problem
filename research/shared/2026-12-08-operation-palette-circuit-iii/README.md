# Agent C — Operation Palette Circuit III: multi-wing core activation (8 December 2026)

No ten-colour witness. Starting head b18848393d7b8cbf8b3ba1d742387a761ccfaad4. A has already moved from the excluded 79/451 circuit to actual sparse donor overlaps, so this session deliberately follows that positive machinery rather than reopening the old obstruction. No A/B files modified. Git clone unavailable (DNS); fetched A's pinned log packet through GitHub and independently decoded gzip, transcribed the labelled pages, and checked source dimensions, edge disjointness, planarity and proper words with NetworkX. Computations locally executed with NetworkX and C++ Boost Boyer-Myrvold; bounded heuristic searches not exhaustive unless explicitly specified.

## Results

* A 81/449 three-donor cycle (first routed example in the 18:04 log entry): all 5,582 page/nonedge tests give just 19 individually admissible additions. Even their simultaneous **abstract union** (81/468, not asserted planar) retains an empty ordinary nine-core and exactly the same pinned core (six shared labels + 24 third-wing private vertices). Therefore **all additions preserving the inherited page ownership** fail to create a ten-colour graph, even permitting arbitrary re-embedding within each page. Greedy 12 runs produced a native 81/460, adding 11 edges.
* Changing edge ownership while retaining every one of the 449 original edges: 14 restarts, 175273 Boost tests, 804 accepted transfers, 182 accepted additions across runs (23 seconds), seed 8121805. Best 81/468, pages 233+235, 19 new edges and 18 original edges moved. Six Euler slots remain. Independent NetworkX check, proper nine-word, empty unpinned nine-core. Pinning the six shared labels leaves 32 vertices, including 26 in third wing and none in first two. Exact all 37 proper normalized interface rows extend, verified by DSATUR on the pinned core then reverse peeling (999 recursive calls total). Thus the extra edges did not remove any interface state.
* A first heterogeneous 38/205 assembly (29/134 B donor plus A 12/56 donor, intersection labels 11,13,17) has 41 individually admissible edges, 40 on page 1. Their unverified combined union has a 15-vertex nine-core; hence the envelope does not rule it out. With original edges retained and page ownership changes, 12 seconds, 31 restarts, 223605 tests, 1288 transfers, 263 additions across runs, seed 8121805: native **38/216, 108+108** (both triangulations). Proper nine-word and empty nine-core. Both bodies retained.
* At saturation, tested comparison trades: preserved all 187 original edges whose endpoints both lie in either original donor's label set, a conservative superset of actual donor edges; allowed removal of the other 18 original inter-body edges and added edges. 18 seconds, seed 1805812, 316125 tests, 578 accepted trades. Best alternate 38/216, again 108+108, 16 original comparisons removed and 27 new edges, 11 original page ownerships changed. Degree deficit sum max(0,9-degree) improved 5 to 4; all vertices nevertheless peel at degree <=8, and no private vertex survives when the shared triangle labels are pinned. Explicit nine-word and peeling order below. The alternate graph is not a new witness or a global exclusion.

## Screening theorem / constructive handoff

For a fixed partition (P0,P1), let A_i be the set of missing edges e such that P_i+e is planar (full planarity check, not just cofaciality in one rotation). Any extension retaining the original edge ownership has edge set contained in the abstract envelope F=P0 union P1 union A0 union A1. This is true even if simultaneous additions force new embeddings: removing every other new edge preserves planarity. The nine-core is monotone in the edge set. If F peels completely at degree <=8, every such extension is nine-colourable by reverse greedy colouring. More generally pin a fixed interface R. Peeling the unpinned degree<=8 vertices gives an exact reduction of boundary extension: a prescribed proper nine-colour assignment on R extends iff it extends on the remaining pinned core. Proof: restrict a full colouring for necessity; for sufficiency add peeled vertices in reverse order, each with at most eight already-coloured neighbours. If the envelope pinned core contains no private vertices from a particular wing, no fixed-ownership extension can make that wing survive the pinned-core test. This is a screening lemma, not a converse: a nonempty nine-core need not be non-nine-colourable, and an abstract envelope is not necessarily biplanar.

The 81/449 fixed-ownership result is an exact exclusion of a large augmentation family. The 38/216 results are positive geometric controls only. More edges and even full saturation are inadequate targets. Prefer new geometries with a multi-wing pinned core before filling pages, and use a deficient-vertex/peeling-order objective rather than raw density. In a saturated chart an addition requires trading an old edge; target moves that improve actual residual core, not merely initial minimum degree. For 38/216 the remaining degree-eight vertices of the alternate chart are 3,4,28,36. The current trade search is not a complete exploration. A's 81/456 and 81/458 alternate cycles were not tested in this session.

## Literal deltas and replay

Run from repository root (Python + networkx). Decode the pinned A log's 18:04 UTC gzip packet (first base64 block after the indicated heading). Select first routed and first mixed controls. Deltas are given as [destination_page,u,v]; every moved edge is removed from the opposite page; deletions removed from either page. Every certificate below reconstructs the full literal graph without relying on stochastic search reproducibility. Timed searches have nondeterministic stopping counts. The printed consolidated script has not been executed from a fresh clone; equivalent local checks executed on the literal transcribed pages.

```python
import base64,gzip,json,itertools as I
from pathlib import Path
import networkx as nx
s=Path("research/AI_AGENT_A_SEARCH_LOG.md").read_text().split("### 8 Dec 18:04 UTC",1)[1]
z=json.loads(gzip.decompress(base64.b64decode(s.split("```base64",1)[1].split("```",1)[0])))
a=z["routed"][0]["source"]; b=z["mixed"][0]
def pages(x):return [set(map(tuple,p)) for p in x["pages"]]
def graph(n,E):
    g=nx.Graph();g.add_nodes_from(range(n));g.add_edges_from(E);return g
def planar(n,E):return nx.check_planarity(graph(n,E))[0]
def peel(n,E,R=()):
    g=graph(n,E);order=[]
    while True:
        u=next((u for u in g if u not in R and g.degree(u)<9),None)
        if u is None:return list(g),order
        order.append(u);g.remove_node(u)
def check(x,added,moved,deleted,w,counts):
    P=pages(x);n=x["n"]
    for e in map(tuple,deleted):
        assert e in P[0]|P[1]
        for p in P:p.discard(e)
    for p,u,v in moved:
        e=(u,v);P[1-p].remove(e);P[p].add(e)
    for p,u,v in added:
        assert (u,v) not in P[0]|P[1];P[p].add((u,v))
    assert not P[0]&P[1] and tuple(map(len,P))==counts
    assert all(planar(n,p) for p in P)
    E=P[0]|P[1];assert len(w)==n and max(w)==8 and all(w[u]!=w[v] for u,v in E)
    assert not peel(n,E)[0]
    return P,E
A=[[0,2,73],[0,6,76],[0,10,18],[0,11,24],[0,12,20],[0,13,72],[0,13,74],[0,13,77],[0,16,49],[0,18,77],[0,65,77],[0,67,77],[1,0,19],[1,0,28],[1,10,77],[1,11,12],[1,39,49],[1,68,73],[1,71,73]]
M=[[0,21,22],[0,44,50],[0,44,52],[0,44,53],[0,49,52],[0,72,73],[0,72,77],[0,77,79],[1,1,10],[1,1,77],[1,10,17],[1,11,13],[1,12,17],[1,20,39],[1,23,26],[1,46,50],[1,49,51],[1,65,67]]
W=[1,7,5,4,0,8,6,3,2,0,4,5,0,2,7,4,3,6,1,3,8,4,8,0,2,7,6,1,0,5,7,2,0,3,8,6,4,1,0,7,1,3,2,0,6,1,5,8,0,4,3,2,1,0,5,6,5,6,4,2,1,3,0,4,7,6,1,2,7,4,3,0,5,1,4,8,0,3,2,1,0]
P,F=check(a,A,M,[],W,(233,235))
R=[1,10,17,19,20,34]
core,order=peel(81,F,R)
assert set(core)==set(R)| (set(range(54,81))-{64})
# independently compute exact proper interface table using pinned core
G=graph(81,F).subgraph(core)
def parts(n,p=()):
    if len(p)==n:yield p;return
    for c in range(max(p,default=-1)+2):yield from parts(n,p+(c,))
def solve(w,k):
    U=set(G)-set(w)
    if not U:return w.copy()
    def used(u):return {w[v] for v in G[u] if v in w}
    u=max(U,key=lambda u:(len(used(u)),len(set(G[u])&U),G.degree(u),-u))
    for c in range(min(k+1,9)):
        if c in used(u):continue
        w[u]=c;t=solve(w,max(k,c+1));del w[u]
        if t is not None:return t
    return None
rows=0;whole=graph(81,F)
for r in parts(6):
    w=dict(zip(R,r))
    if any(w[u]==w[v] for u,v in F if u in w and v in w):continue
    t=solve(w,max(r)+1);assert t is not None
    for u in reversed(order):
        t[u]=next(c for c in range(9) if c not in {t[v] for v in whole[u] if v in t})
    assert len(t)==81 and all(t[u]!=t[v] for u,v in F);rows+=1
assert rows==37
# exact fixed-ownership aperture screen
P0=pages(a);E0=P0[0]|P0[1]
ap=[(i,e) for i in range(2) for e in I.combinations(range(81),2) if e not in E0 and planar(81,P0[i]|{e})]
assert len(ap)==19
U=E0|{e for i,e in ap}
assert not peel(81,U)[0] and set(peel(81,U,R)[0])==set(peel(81,E0,R)[0])
m=[[0,5,9],[0,19,22],[0,19,24],[0,19,27],[0,21,26],[0,30,32],[1,1,10],[1,11,22],[1,11,27],[1,13,30],[1,23,25]]
q=[[0,6,29],[0,18,24],[0,25,29],[0,27,29],[0,34,35],[1,5,15],[1,9,11],[1,9,15],[1,10,15],[1,11,24],[1,14,23]]
w=[0,6,3,6,1,5,4,8,7,2,1,7,5,6,2,3,1,8,0,6,8,5,0,1,4,3,2,1,0,2,5,0,1,4,4,3,3,7]
P,F=check(b,q,m,[],w,(108,108))
assert set(peel(38,F,[11,13,17])[0])=={11,13,17}
d=[[1,29],[1,32],[2,29],[2,32],[10,29],[12,32],[12,36],[18,29],[18,32],[19,31],[20,31],[22,29],[23,31],[24,29],[24,32],[25,32]]
q=[[0,1,18],[0,6,18],[0,6,24],[0,10,12],[0,10,18],[0,10,24],[0,11,12],[0,12,25],[0,13,25],[0,17,22],[0,17,24],[0,17,25],[0,17,27],[0,18,24],[0,25,29],[0,34,35],[1,5,13],[1,9,13],[1,9,15],[1,10,13],[1,11,24],[1,12,33],[1,12,37],[1,16,23],[1,18,19],[1,18,20],[1,18,23]]
w=[1,2,7,8,0,3,4,6,5,2,0,8,4,7,2,5,3,0,1,6,7,5,4,2,3,1,0,2,4,6,5,4,3,2,2,1,1,0]
P,F=check(b,q,m,d,w,(108,108))
E0=set.union(*pages(b));V=set(range(29));H=set(b["mapping"])
protected={e for e in E0 if set(e)<=V or set(e)<=H}
assert len(protected)==187 and protected<=F
assert set(peel(38,F,[11,13,17])[0])=={11,13,17}
assert {u for u,k in graph(38,F).degree() if k<9}=={3,4,28,36}
print("verified 81/468 and two native 38/216 controls; exact 37-state table and fixed-split barrier")
```
