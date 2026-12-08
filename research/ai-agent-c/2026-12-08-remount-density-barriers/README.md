# Agent C — three remount closures and two contact-budget barriers (8 December 2026)

Owner-requested targets, in order: 28/154 (apex 3, 150 drawn), 29/160 (physical-cut remount, apex 6, 155 drawn), 32/178 (apex 7, 172 drawn). **All three exact labelled graphs are nonbiplanar.** Their proper-nine partial drawings remain valid. No witness; bounds remain 9..12.

Source: [Agent A's single-bank packet](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/dcfacffaee0fadf6f8f7e15f7b533b3b726dae19), log attachment single_bank_kernels_1110.gz, zero-based rows 5, 9, 8 respectively. The later [11:27 report](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/c9c734e7884f3f66b06cea76809c7749538ae4a9) excludes the older apex-7 28/154; the present proof covers the new apex-3 target. Agent C decoded the payload, checked the literal graphs, both partial pages using NetworkX 3.6.1, proper nine- and ten-words, donor ranks by join/Ore structure, and the exact projected independent-class partition test. No solver timing inference. The mathematical proofs below are unrestricted.

## 1. Connected-frame two-terminal capacity lemma

Let F be a frame, D a donor, meeting F at just r. Let u,v be nonadjacent frame vertices outside D, with F+uv nonbiplanar. Let H be the induced graph on D+{u,v}, h=|V(H)|>=5. Suppose a full planar two-page partition exists and both restricted frame pages are connected.

There is no same-page u-to-v path with interior in D minus r, since contracting its interior into u in its own page and deleting those interior vertices in the other page produces a planar partition containing F+uv. Hence u,v are in different components of each H-page after deleting r.

If the component orders in one H-page minus r are s_i, with sum h-1 and at least two components, each component plus r has at most 3s_i-3 edges for s_i>=2 and one edge for s_i=1. The sum is at most 3h-8 (maximum at orders 1,h-2, with a possible tie).

In the component containing u plus r, one can add ru if it is absent in that page: the connected frame supplies an r-to-u path with interiors outside this component (even if the path visits v). Restrict the original planar page to that component plus r and the path, and contract the path to an edge. Do the same for the separate component containing v. The augmented planar pieces glue at r. The bound 3h-8 therefore holds AFTER adding absent ru and rv in each page. Across both pages at least two such additions are required, since each edge can occur in at most one page. Consequently

    |E(H)| <= 6h-18.

This is a necessary condition for the full graph; it does not assume fixed rotations or ownership.

### 28/154 apex-3 application

F=0..17 has 94 edges. Each frame page has at least 46 (other page at most 48); a disconnected planar graph on 18 labels has at most 45. Both are connected. u=0,v=1,r=3,D={3,18,...,27}. H has 13 vertices and 62 edges, exceeding the lemma's bound 60. The forbidden F+01 contains the literal K9 on {0,1,2,3,4,5,6,7,9}. Thus nonbiplanar. The four missing edges are [(2,5),(2,16),(13,15),(14,16)].

**Whole-family consequence:** retain this 18/94 frame, an order-11 donor with at least 50 edges meeting the frame at exactly one apex, and complete pair coverage (every donor vertex adjacent to at least one of 0,1). The apex cannot itself be either terminal, since they are nonadjacent. The ten private vertices require at least ten contacts; the apex requires at least one terminal edge. Hence H has at least 50+10+1=61 edges, already above 60. All such apex choices, donor internal graphs and contact assignments fail. To keep this frame and architecture the order-11 donor must have at most 49 edges (necessary only); or relax the frame sufficiently to permit a disconnected page, or change the overlap/coverage mechanism.

## 2. Dense centre-and-donor contraction lemma

Let F and D meet at exactly r and let c be a frame vertex outside D. Put S=D+{c}, |S|>=4. In a putative two-page partition, if |E(S)|>=6|S|-13, then each restricted S-page has at least 3|S|-7 edges. A disconnected planar graph or one with a cut vertex has at most 3|S|-8 edges: split the graph at a cut and sum the planar edge bounds, including one-edge bridge pieces. Both S-pages must therefore be 2-connected.

After deleting r, the remaining induced S-page is connected on each page. Contract it to c independently on the two pages. This preserves all frame labels and frame edges, including r. Every frame vertex v outside S that has a private donor neighbour now sees c in at least one page. Discard duplicate copies of edges. If the frame augmented by these edges is nonbiplanar, so was the original graph. To avoid this contraction obstruction at least two units of slack in S are needed: |E(S)|<=6|S|-14.

### 29/160 and 32/178 applications

Both have the identical frame F=0..18 with 95 edges. The missing star has centre 0 and leaves L={1,2,4,10,16,17}. Adding all six edges supplies the literal K9 on {0,1,2,4,5,6,7,8,10}.

| target | r | S order | S edges | private vertex not adjacent to 0 | its external neighbours |
|---|---:|---:|---:|---:|---|
| 29/160 physical cut | 6 | 12 | 60 | 24 | 1,2,4,10,16,17 |
| 32/178 | 7 | 15 | 78 | 19 | 1,2,4,10,16,17 |

Both S subgraphs saturate the Euler cap. Contracting as above restores the six missing frame edges, hence K9. The physical cut in the 29/155 chart does not overcome this donor-side condition.

## 3. Whole-family contact-budget exclusion

Keep the identical 19/95 frame and its six-leaf virtual star. Allow ANY donor with d private vertices (d>=2) and one actual shared apex, with at least 5d internal edges. Require every donor vertex to see 0 or every star leaf (complete simultaneous pair coverage). The apex cannot be centre or leaf, since that would violate coverage at the apex for one missing edge. Let x count private donor vertices not adjacent to 0.

The distinct cross contacts number at least d-x+6x. Euler on the full graph therefore demands

    95+5d+d+5x <= 6(19+d)-12 = 102+6d,

so x<=1. But S has d+2 labels and at least 5d+d-x>=6d-1=6|S|-13 edges, even without the centre-apex edge. If x=1, its private vertex sees every leaf. The dense-centre lemma restores the full star, contradiction. If x=0 and the apex sees 0, S exceeds Euler by at least one. Otherwise coverage requires an apex not adjacent to 0 that sees all six leaves. The actual frame has no such vertex: among possible nonneighbour apices 3,9,11,12,13,14,15, each misses at least one leaf, respectively 1,1,1,1,1,1,1. Thus x=0 is also impossible.

This excludes all complete-cover contact redistributions and all single-apex choices on that fixed frame with a donor of density at least 5d, not just the two named packets. Both the 11/50 and 14/65 donors have exactly that density. Increasing their size at unchanged density does not solve the problem. The x=0 literal frame check is required when applying the argument to a different frame.

## 4. Constructive handoff

Stop retrying these three masks. In particular, a new single-apex remount on the same frame with the same coverage and density is not progress toward a positive target. Seek sparser actual rank-nine donors, a different frame/virtual-star pattern, a projected-class argument not requiring complete coverage of every star edge, or genuine shared multi-vertex geometry. The necessary centre-donor slack is two edges, not one. No claim of novelty in the literature for these elementary lemmas.

## Portable literal replay

Python + NetworkX from repository root. Checks labelled inputs, partial geometry, both colour words, donor structures, projected non-nine arguments and the precise premises of the three closures. The inequalities and contractions above are the proof, not a solver output.

```python
import itertools as it,json,gzip,base64,networkx as nx
from functools import lru_cache
from pathlib import Path
def e(a,b):return tuple(sorted((a,b)))
def K(V):return set(it.combinations(sorted(V),2))
def es(W):return {e(*z) for z in W}
def graph(V,E):
 g=nx.Graph();g.add_nodes_from(V);g.add_edges_from(E);return g
lines=Path('research/AI_AGENT_A_SEARCH_LOG.md').read_text(encoding='utf-8').splitlines()
i=next(i for i,v in enumerate(lines) if v.startswith('**single_bank_kernels_1110.gz'))
while not lines[i].startswith('```'):i+=1
j=i+1
while not lines[j].startswith('```'):j+=1
data=json.loads(gzip.decompress(base64.b64decode(''.join(lines[i+1:j]))))
frames=[]
for idx,n,m,drawn,r,missing in [
 (5,28,154,150,3,[(2,5),(2,16),(13,15),(14,16)]),
 (9,29,160,155,6,[(0,28),(1,24),(4,7),(11,14),(17,24)]),
 (8,32,178,172,7,[(0,5),(0,22),(0,30),(2,6),(5,9),(11,15)])]:
 a=data[idx];E=es(a['edges']);P,Q=map(es,a['pages']);F=set(a['frame_vertices']);D=set(a['donors'][0]);H=E&K(F);J=E&K(D)
 assert a['n']==n and len(E)==m and len(P|Q)==drawn and not P&Q and P|Q<=E
 assert E-P-Q==es(missing) and F&D=={r} and F|D==set(range(n))
 assert all(nx.check_planarity(graph(range(n),p))[0] for p in (P,Q))
 for word,W,k in [(a['nice'],P|Q,9),(a['ten'],E,10)]:
  assert len(word)==n and all(0<=c<k for c in word) and all(word[u]!=word[v] for u,v in W)
 G=graph(D,J);U={v for v in D if G.degree(v)==len(D)-1};B=D-U
 if len(D)==11:
  assert len(U)==6 and len(B)==5 and nx.is_connected(G.subgraph(B)) and all(G.subgraph(B).degree(v)==2 for v in B)
 else:
  assert len(U)==3
  head={21,22,24,25,27,31};tail={20,26,28,29,30};p,q=24,31
  assert head|tail==B and not head&tail and K(head)-J=={(p,q)} and K(tail)<=J
  assert all(sum(e(w,t) in J for t in (p,q))==1 for w in tail)
  assert all(set(z)&{p,q} for z in J if set(z)&head and set(z)&tail)
 allowed=[]
 for k in range(1,len(F)+1):
  W=[frozenset(T) for T in it.combinations(sorted(F),k) if not K(T)&H and any(all(e(u,v) not in E for u in T) for v in D)]
  if not W:break
  allowed+=W
 @lru_cache(None)
 def fit(R,k):
  if not R:return True
  if not k:return False
  u=min(R);return any(fit(R-T,k-1) for T in allowed if u in T and T<=R)
 assert not fit(frozenset(F),9)
 if n==28:
  assert len(H)==94 and len(F)==18 and len(J)==50 and len(E&K(D|{0,1}))==62
  assert (0,1) not in H and K({0,1,2,3,4,5,6,7,9})<=H|{(0,1)}
 else:
  assert len(H)==95 and len(F)==19 and len(J)==5*(len(D)-1)
  S=D|{0};assert len(E&K(S))==6*len(S)-12
  x,=D-{v for v in D if e(0,v) in E}
  L={1,2,4,10,16,17}
  assert all(e(v,x) in E and e(0,v) not in H for v in L)
  assert K({0,1,2,4,5,6,7,8,10})<=H|{e(0,v) for v in L}
  assert all(any(e(t,v) not in H for v in L) for t in F-L-{0} if e(0,t) not in H)
  frames.append(H)
 print(n,m,drawn,'literal closure verified')
assert frames[0]==frames[1]
```
