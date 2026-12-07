import base64,gzip,itertools as it,json
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
def e(a,b):return tuple(sorted((a,b)))
def es(u):return {e(*f)for f in u}
def K(S):return {e(u,v)for u,v in it.combinations(S,2)}
def read(f):return json.loads(gzip.decompress(base64.b64decode(f.read_text())))
z=read(P/'smaller-cross-bank-coalescence.json.gz.b64');a=z['base'];b=z['original'];c=z['folded']
d=a['donor'];D=es(d['edges']);A,B=d['blocks'];Q={f for f in D if max(f)<11}|{(0,2)}
G=nx.Graph(Q);U={v for v,k in G.degree if k==10};V=G.subgraph(set(G)-U)
assert len(U)==6 and len(V)==5 and nx.is_connected(V)and all(k==2 for v,k in V.degree)
assert D==(Q-{(0,2)})|(K(A)-{(0,11)})|(K(B)-{(11,19)})|{(2,19)} and len(D)==120
L=[0,1,2,3,16];R=list(range(4,12));g=9;O=[18,19];S=[12,13,14,15,17];F=es(a['frame'])
assert K(L)|K(R)|K([g,*O])<=F
H=F.copy();banks=[]
for p,r,t in zip(L,S,a['rows'],strict=True):
    x=t['row'];J=dict(t['mapping']);Z=set(x['omit'])
    assert len(J)==len(set(J.values()))==28 and J[27]==p
    assert {J[v]for v in Z}=={r,g,*O}
    assert all(e(p,u)in F or e(r,u)in F for u in R if u!=g)
    E=D|{e(v,27)for v in set(range(27))-Z};assert E==es(x['edges'])
    H|={e(J[u],J[v])for u,v in E};banks.append(set(J.values())-set(range(20)))
assert H==es(a['edges']) and len(H)==788 and a['n']==135
J=b['quotient_map'];n=c['n'];C=c['geometry_labels'];I=[]
assert sorted(v for G in C for v in G)==list(range(182)) and len(J)==182
for A in C:
    U={J[x]for x in A};assert len(U)==1;I.append(U.pop())
assert len(I)==n<=164 and set(I)==set(range(135)) and I.count(18)==I.count(19)==1
old=[es(b[f'edges_part{j}'])for j in (1,2)];links=[es(U)for U in b['cross_bank_edges']]
X={e(J[u],J[v])for W in links for u,v in W};own={v:i for i,B in enumerate(banks)for v in B}
assert len(X)==5 and not X&H and all(own[u]!=own[v]for u,v in X)
assert all(A<=B for A,B in zip(links,old,strict=True))
assert {e(J[u],J[v])for W in old for u,v in W}==H|X
W=[es(c[f'edges_part{j}'])for j in (1,2)];E=set.union(*W)
assert not W[0]&W[1] and len(E)==793 and {e(I[u],I[v])for u,v in E}==H|X
t=a['ten'];nine=c['colouring9']
assert len(t)==135 and set(t)<=set(range(10)) and all(t[u]!=t[v]for u,v in H|X)
assert len(nine)==n and set(nine)<=set(range(9)) and all(nine[u]!=nine[v]for u,v in E)
for U in W:
    G=nx.Graph(sorted(U));G.add_nodes_from(range(n));p,S=nx.check_planarity(G);assert p;S.check_structure()
print('exact-ten 135/793; full native proper-nine',n,list(map(len,W)),'five physical cross-bank links')
