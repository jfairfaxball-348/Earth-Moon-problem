"""Replay the 29/134 source, two real covers, and the K8-free two-receiver theorem."""
import argparse,gzip,json
from itertools import combinations
from pathlib import Path
import networkx as nx
HERE=Path(__file__).resolve().parent
def load(name):return json.loads((HERE/name).read_text())
def E(q):return set(map(tuple,q))
def e(u,v):return tuple(sorted((u,v)))
def K(n):return set(combinations(range(n),2))
def rank9(E0,n):
 complement=K(n)-E0
 if n==9:
  assert not complement
 else:
  assert n==11
  V={v for q in complement for v in q}
  assert len(V)==len(complement)==5
  assert all(sum(v in q for q in complement)==2 for v in V)
  # The five-site complement is C5: disjoint simple cycles require >=6 sites.
  # Its complement on these same five sites is also C5. The other six form
  # a literal K6 fully adjacent to it: chi = 6+3.
def proper(w,edges,k):
 return all(0<=u<len(w)for u in set(sum([list(f)for f in edges],[]))) and all(0<=c<k for c in w)and all(w[u]!=w[v]for u,v in edges)
def donor():
 D=load('sparse134-donor.json')
 F=E(D['base_edges']);V=set(range(11));rank9(F,11)
 for s in D['steps']:
  B=E(s['local_edges']);a,b=s['local_gap'];p=tuple(s['old_edge']);M=dict(s['new_map']);n=s['local_order']
  assert e(a,b)not in B and p in F and set(M)==set(range(n)) and len(set(M.values()))==n
  rank9(B|{e(a,b)},n)
  x,=V&set(M.values())
  assert x in {M[a],M[b]} and x in p
  y,=set(p)-{x};z,={M[a],M[b]}-{x};assert e(y,z)==tuple(s['bridge'])
  F=(F-{p})|{e(M[u],M[v])for u,v in B}|{e(y,z)};V|=set(M.values())
  # An eight-colouring would give the same hue at each deleted edge's ends
  # in its own parent. The new bridge joins the two far ends, impossible.
 assert V==set(range(29)) and F==E(D['edges']) and len(F)==134
 assert len(D['word9'])==29 and proper(D['word9'],F,9)
 for v,w in enumerate(D['vertex_deletion_words']):
  assert len(w)==29 and w[v]==-1 and all(0<=w[i]<8 for i in V-{v})
  assert all(w[u]!=w[t]for u,t in F if v not in (u,t))
 assert len(D['vertex_deletion_words'])==29
 return F
def geometry(F):
 D=load('double-cover134-best.json');n=D['n'];H=E(D['edges']);P=list(map(E,D['pages']));B=D['guards']
 assert n==37 and len(H)==192 and len(D['word9'])==n and proper(D['word9'],H,9)
 assert (P[0]|P[1])==H and not P[0]&P[1] and list(map(len,P))==[94,98]
 assert {e for e in H if e[1]<29}==F and not any(u>=29 for u,v in H)
 assert B==list(range(29,37))
 for i,p in enumerate(P):
  X=nx.PlanarEmbedding();X.set_data(dict(enumerate(D['rot'][i])));X.check_structure()
  assert {e(u,v)for u,v in X.edges}==p
  G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(p);assert nx.check_planarity(G)[0]
 graph=nx.Graph(sorted(H));assert max(map(len,nx.find_cliques(graph)))==7
 N={v:{u for u,w in H if w==v}for v in B}
 for A in [B[:4],B[4:]]:
  assert sorted(u for v in A for u in N[v])==list(range(29))
 C=[set(z)for j in range(1,9)for z in combinations(B,j)if set.union(*(N[v]for v in z))==set(range(29))]
 M={tuple(sorted(v))for i,v in enumerate(C)if not any(q<v for q in C[:i])}
 assert M==set(map(tuple,D['minimal_covers'])) and len(M)==6
 print('37/192: pages 94+98, exact nine by the Hajós source; six minimal guard covers')
def theorem(F,cnf,adjacent=False):
 from pysat.card import CardEnc
 from pysat.formula import IDPool
 V=IDPool();y=lambda u,j:V.id((u,j))
 M=sorted(tuple(sorted(c))for c in nx.find_cliques(nx.Graph(sorted(F)))if len(c)>=6)
 assert len(M)==24 and all(len(c)==7 for c in M)
 if adjacent:
  sixes=sorted({t for q in M for t in combinations(q,6)})
  # A K8 using both receivers would have a common K6 on the old body.
  C=[[y(u,j)for u in t for j in (0,1)]for t in sixes]
 else:
  C=[[-y(u,0),-y(u,1)]for u in range(29)]
 C += [[y(u,j)for u in q]for q in M for j in (0,1)]
 C += CardEnc.atleast([y(u,j)for u in range(29)for j in (0,1)],19 if adjacent else 18,vpool=V).clauses
 with gzip.open(HERE/'sparse134-design-words.json.gz','rt')as f:D=json.load(f)
 assert D['closed'] and not D['deferred'] and len(D['words'])==8044
 if adjacent:
  with gzip.open(HERE/'sparse134-adjacent-extra.json.gz','rt')as f:Z=json.load(f)
  assert Z['closed'] and not Z['deferred'] and len(Z['words'])==1932
  D['words']+=Z['words']
 for s in D['words']:
  w=list(map(int,s));assert len(w)==29 and proper(w,F,9) and 0 in w and 1 in w
  C.append([-y(u,c)for u,c in enumerate(w)if c<2])
 v=max(abs(x)for q in C for x in q)
 cnf.write_text(f'p cnf {v} {len(C)}\n'+''.join(' '.join(map(str,q))+' 0\n'for q in C))
 print(len(D['words']),'literal nine-word constraints verified. Check the RUP against the emitted CNF.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--cnf',type=Path);p.add_argument('--adjacent',action='store_true');o=p.parse_args()
 F=donor();geometry(F)
 if o.cnf:theorem(F,o.cnf,o.adjacent)
