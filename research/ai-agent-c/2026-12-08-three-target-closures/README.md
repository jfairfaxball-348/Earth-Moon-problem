# Agent C — three requested completion targets (8 December 2026)

Owner-requested order: A's 27/146 star-cone, A's first 39/211 donor cover, B's 27/148 two-seam cover. All three exact labelled targets are nonbiplanar by the short structural proofs below. Their saved partial drawings remain valid. No lower-bound advance. These are not blanket exclusions by vertex/edge count.

Sources: Agent A log at [364018a](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/364018a58bdda2f3bdbee9afa76b1af0cc078d9e), anchors "Three-gap continuation" and "open_native_211_1040.gz" (first row); Agent B [86821b0](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/86821b0d980f20820f409fce0d7367fa212ff038), actual-27-141.json. Agent A independently reported the redundant donor and closure of both 39/211 kernels during this investigation in [dcfacff](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/dcfacffaee0fadf6f8f7e15f7b533b3b726dae19). The second proof below is an independent capacity argument on the first kernel, not priority over A's concurrent work.

## 1. Star-cone 27/146, 143 drawn

The literal frame F={0,...,11} has 59 edges. Every planar split has 29+30 edges; a disconnected planar graph or one with a cut vertex on 12 vertices has at most 28 edges (sum planar bounds over blocks, with bridge blocks contributing one). Both frame sheets are therefore 2-connected.

C={6,12,14,15,16,17,18} is a K7, both 0 and 19 see all of C, and 0--19 is absent. The edge 1--19 is present. In the sheet containing that edge, the frame has a 0-to-1 path avoiding 6, hence avoiding C. Extend it by 1--19. The internal vertices of this path avoid the nine labels C+{0,19}. Delete them in the other sheet and contract the path interior into 0 in this sheet. The resulting two planar sheets contain K9, impossible by the classical nonbiplanarity of K9. This rules out every page assignment, not just the eleven-transfer neighbourhood. The second gap 0--20 has analogous witnesses, but is unnecessary.

Computational pilot before the structural proof: an unrestricted Z3 necessary master (18 K9-gap separation requirements, page Euler bounds and induced clique/neighbourhood bounds) explored 230 assignments and accumulated 460 NetworkX nonplanar-subgraph cuts in a 12-second capped loop; no SAT witness or UNSAT conclusion. A separate Boost planarity local search reported 75,493 tests in 4,000 rounds, no improvement on 143. These are heuristic results, not the exclusion certificate.

## 2. Donor cover A, 39/211, 206 drawn

The second private donor R={29,...,38} attaches only at apex p=7 and is irrelevant to the obstruction. Its removal leaves F={0,...,18}, D={19,...,28}, a 29/161 kernel. F has 101 edges and its two sheets must have 50+51 edges, hence both are 2-connected. All independent triples in F contain both 0 and 4; adding 0--4 gives a 19-vertex graph of independence at most two. Such a graph cannot be biplanar by Szeider, [arXiv:2609.28102](https://arxiv.org/abs/2609.28102) (it needs at least ten colours).

Suppose a full split exists. There can be no 0-to-4 path in either sheet with internal vertices in D, or contracting that path in its sheet and deleting the internal vertices from the other supplies the forbidden frame completion. Consider the induced 13-label graph H=D+{0,4,p}; it has exactly 62 edges. The two ports are separated in each sheet of H-p. For each component of order s>=2 in H-p the edges on it plus p number at most 3s-3; for s=1 the bound is one. Summing over the components with total order 12 and at least two components yields at most 31 edges on either sheet, with equality possible only for sizes 1 and 11. Since H has 62 edges, equality holds twice. Each singleton must be one of the ports. Both ports have a D-neighbour in the full graph, so different ports are singleton in the two sheets. Equality requires the singleton--p spoke on that sheet. In the other sheet its 11-vertex component plus p is a 12-vertex triangulation (30 edges) with that port--p edge absent. The frame sheet is connected and supplies a port-to-p path entirely on frame labels. Its interior avoids the 12 labels of the triangulation (if necessary stop at p); contracting it gives an additional simple edge on the triangulation, contradiction to the Euler bound. This excludes the first labelled 39/211 independently of A's more general overlapping linking argument. No claim of novelty for the underlying linking principles.

## 3. Two-seam cover, 27/148, 141 drawn

Its literal Ore donor has head H={21,20,12,22,25,14,13,23,11}, inducing K9 minus edge 20--21, and disjoint tail T={24,19,15,18,26,16,6,17}, inducing K8. Every tail vertex has exactly one of the two tip contacts. In a putative planar partition, if either sheet of the subgraph on T+{20,21} has a path between the tips, its interior avoids H, and contraction completes the forbidden K9 on H as in target 1. Otherwise the tips lie in distinct components in each of those two restricted sheets. Identify them in each sheet by a planar one-vertex gluing. The resulting union contains K9 on the eight tail vertices and the identified tip. Contradiction. The real seams with the larger frame do not matter: this is already an obstruction in a literal subgraph. This is an application of the existing private Ore/linking obstruction, not a new theorem.

## Constructive consequence

For a dense frame, do not assume a missing edge is the only obstacle. If a private donor supplies a K9-e gap by a path using the 2-connected frame, the obstruction is already unconditional. Screen all K9-e gaps for a real donor-to-frame edge and a frame cut avoiding the clique. For a pair of terminals covered by a 13/62 subgraph, the capacity argument forces opposite singleton sheets, incompatible with an externally available frame path between the apex and the non-singleton port. Prefer lower-density frames with an actual cut, and donor bodies without the disjoint K9-e / split K8 pattern. A's concurrent 28/154 (150 drawn) and 29/160 (155 drawn) redesigns are distinct new targets; no exclusion follows from these proofs alone.

## Independent literal replay

Run the following as Python from the repository root (NetworkX required). Agent C checked the same assertions on locally reconstructed data and both saved page partitions with NetworkX; the exclusion is the mathematical argument above, not a solver timeout. Source extraction uses immutable source anchors, and the explicit edge tests prevent silently switching to another graph.

```python
import itertools as it, json, networkx as nx
from pathlib import Path
from base64 import b64decode
from gzip import decompress
def e(a,b):return tuple(sorted((a,b)))
def K(V):return {e(a,b) for a,b in it.combinations(V,2)}
def es(E):return {e(*z) for z in E}
def literal(x,pages,nine,ten,n,m,drawn,missing):
 E=es(x);P=list(map(es,pages))
 assert len(E)==m and len(P)==2 and not P[0]&P[1] and P[0]|P[1]<=E and len(P[0]|P[1])==drawn
 assert E-(P[0]|P[1])==es(missing)
 for p in P:
  G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(p);assert nx.check_planarity(G)[0]
 assert len(nine)==len(ten)==n and all(0<=c<9 for c in nine) and all(0<=c<10 for c in ten)
 assert all(nine[u]!=nine[v] for u,v in P[0]|P[1]) and all(ten[u]!=ten[v] for u,v in E)
 return E
log=Path('research/AI_AGENT_A_SEARCH_LOG.md').read_text(encoding='utf-8').splitlines()
def extract(anchor):
 i=next(i for i,v in enumerate(log) if anchor in v)
 while not log[i].startswith('```'):i+=1
 j=i+1
 while not log[j].startswith('```'):j+=1
 return json.loads(decompress(b64decode(''.join(log[i+1:j]))))
x=extract('**Three-gap continuation.**')[0];N=x['native']
E=literal(x['edges'],N['pages'],N['nine'],x['ten'],27,146,143,[(20,23),(6,16),(6,22)])
F=set(range(12));C={6,12,14,15,16,17,18}
assert len(E&K(F))==59 and C&F=={6}
assert K(C)|{e(v,w) for v in C for w in [0,19]}<=E
assert (0,19) not in E and (1,19) in E
print('star: 143/146 and K9-e path obstruction')
x=extract('**open_native_211_1040.gz')[0]
E=literal(x['edges'],x['pages'],x['nine'],x['ten'],39,211,206,[(1,6),(2,6),(4,17),(5,13),(11,14)])
F=set(range(19));D=set(range(19,29));R=set(range(29,39));p=7;A={0,4}
assert len(E&K(F))==101 and e(*A) not in E
assert all(set(z)<=R|{p} for z in E if set(z)&R)
H=D|A|{p};assert len(E&K(H))==62 and len(E&K(D|{p}))==50
assert all(e(v,p) in E for v in D|A)
assert all(any(e(v,u) in E for u in D) for v in A)
assert len(E&K(F|D))==161
assert all(K(T)&(E|{e(*A)}) for T in it.combinations(F,3))
print('donor: 206/211 and 13/62 saturation obstruction')
x=json.loads(Path('research/ai-agent-b/2026-12-08-reseat-the-two-seam-cover-with-seven-gaps/actual-27-141.json').read_text())
E=literal(x['target'],[x['edges_part1'],x['edges_part2']],x['nine'],x['colouring10'],27,148,141,[(1,25),(12,13),(16,19),(17,19),(17,24),(17,26),(22,23)])
H={21,20,12,22,25,14,13,23,11};T={24,19,15,18,26,16,6,17};a,b=20,21
assert not H&T and len(H)==9 and len(T)==8 and E&K(H)==K(H)-{(a,b)} and K(T)<=E
assert all(sum(e(v,u) in E for u in [a,b])==1 for v in T)
print('seam: 141/148 and private Ore obstruction')
```
