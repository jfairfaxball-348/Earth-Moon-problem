"""Verify native flag gates by the old middle-wing cut disjunction."""
from itertools import combinations,product
from pathlib import Path
import json,networkx as nx
P=Path(__file__).resolve().parent
load=lambda x:json.loads((P/x).read_text())
e=lambda u,v:tuple(sorted((u,v)))
E0=lambda x:set(map(tuple,x))
A=load('Achain21-source-proof.json')
Q=E0(A['base_edges']);C=set(combinations(range(11),2))-Q;V={v for q in C for v in q}
assert len(C)==len(V)==5 and all(sum(v in q for q in C)==2 for v in V)
# Q therefore needs nine; a colouring using at most eight on Q missing
# some edges must make at least one of those missing edges monochromatic.
Z=load('Achain31-source-proof.json');U=Z['blocks'];F=E0(Z['edges'])
M=[E0(E)for E in Z['missing']]
assert len(U)==3 and all(len(set(h))==11 for h in U)
assert set(U[0])&set(U[1])=={5} and set(U[1])&set(U[2])=={11} and not set(U[0])&set(U[2])
assert M==[{(2,5)},{(5,15),(11,17)},{(11,23)}]
assert E0(Z['bridges'])=={(2,15),(17,23)}
old=E0(Z['bridges'])
for labels,missing in zip(U,M):
 G={e(labels[u],labels[v])for u,v in Q}
 assert missing<=G;old|=G-missing
assert F==old and len(F)==148
def artifact(mode,extra,page,dead,counts):
 D=load(f'Achain31-wing-{mode}-control.json');E=E0(D['edges']);R=list(map(E0,D['pages']))
 T=D['pairs'];assert T==[[31,32],[33,34],[35,36]]
 for W,G in zip(U,T):
  assert sorted(u for u,v in E if v in G)==sorted(W)
 assert D['n']==37 and {f for f in E if f[1]<31}==F|extra
 assert not any(u>=31 for u,v in E)
 assert not R[0]&R[1] and R[0]|R[1]==E and list(map(len,R))==counts
 for i,p in enumerate(R):
  A=nx.PlanarEmbedding();A.set_data(dict(enumerate(D['rot'][i])));A.check_structure()
  assert {e(u,v)for u,v in A.edges}==p
  assert extra<=R[page]
 assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==7
 # For 111 both outer equalities hold and at least one middle equality
 # holds; whichever it is, the corresponding bridge sees one hue twice.
 if mode=='incoming':
  # With cut (5,15) restored, middle activation forces (11,17) equal;
  # right activation forces (11,23) equal, contradicting (17,23).
  assert extra=={(5,15)} and dead=={'011','111'}
 if mode=='outgoing':
  # Restoring (11,17) instead forces (5,15), so left+middle contradict (2,15).
  assert extra=={(11,17)} and dead=={'110','111'}
 assert set(D['missing'])==dead
 W=D['flag_words'];assert set(W)=={''.join(map(str,a))for a in product((0,1),repeat=3)}-dead
 for f,w in W.items():
  assert len(w)==37 and all(0<=c<9 for c in w)and all(w[u]!=w[v]for u,v in E)
  assert ''.join(str(int(w[a]==w[b]))for a,b in T)==f
 print(mode,len(E),counts,'exact nine and exact flags',sorted(W))
artifact('base',set(),0,{'111'},[89,92])
artifact('incoming',{(5,15)},0,{'011','111'},[90,92])
artifact('outgoing',{(11,17)},1,{'110','111'},[89,93])
