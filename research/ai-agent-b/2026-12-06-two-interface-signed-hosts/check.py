"""Check actual pages, parent proofs, identification maps and all feasible flag assignments."""
import gzip,itertools,json
from pathlib import Path
import networkx as nx
raw=json.loads(gzip.decompress(Path(__file__).with_name('constructions.json.gz').read_bytes()))
def e(u,v):return tuple(sorted((u,v)))
def pp(z):return [set(map(tuple,W))for W in z['pages']]
def proper(n,P,c):
 E=P[0]|P[1]
 assert len(c)==n and min(c)>=0 and max(c)<9 and all(c[u]!=c[v]for u,v in E)
def geom(n,P):
 assert not P[0]&P[1]
 for W in P:
  assert all(0<=u<v<n for u,v in W)
  G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(W);q,R=nx.check_planarity(G);assert q;R.check_structure()
def morph(P,m):
 D={int(a):b for a,b in m.items()};assert len(set(D.values()))==len(D)
 return [{e(D[u],D[v])for u,v in W}for W in P],D
def neg(z,S):
 n=z['n'];U=list(map(tuple,z['ports']));D={i:i for i in range(n)}
 for u,v in U:D[v]=u
 Q={e(D[u],D[v])for u,v in S[0]|S[1]};L=sorted(set(D.values()))
 assert len(L)==10 and Q==set(itertools.combinations(L,2))
 return U
def pos(z,S):
 U=list(map(tuple,z['ports']))
 assert z['n']==10 and S[0]|S[1]==set(itertools.combinations(range(10),2))-set(U)
 return U
def profiles(z,R,U,bad):
 n=z['n'];geom(n,R)
 assert R==[set(map(tuple,z[f'edges_part{j}']))for j in (1,2)]
 assert U==list(map(tuple,z['ports'])) and tuple(z['forbidden'])==bad
 C={}
 for x,w in z['phase_projection']:
  proper(n,R,w);assert tuple(x)==tuple(int(w[u]==w[v])for u,v in U);C[tuple(x)]=w
 assert set(C)==set(itertools.product((0,1),repeat=len(U)))-{bad}
 print(n,len(R[0]|R[1]),len(U),'flags;',len(C),'checked whole-graph palettes')
for z in raw['hybrid']:
 G=z['negative'];W=pp(G);V=neg(G,W);n0=G['n'];geom(n0,W);S=tuple(G['isolated_seam']);C=tuple(G['cofacial_seam'])
 assert S==V[0] and C==V[1]
 assert all(S[1-j] not in u for j,Y in enumerate(W)for u in Y)
 for Y in W:geom(n0,[Y|{C},set()])
 R=[Y.copy()for Y in W];U=[];fresh=set()
 for flag,k in zip((S,C),('positive_binary','positive_ternary'),strict=True):
  G0=z[k];P=pp(G0);A=pos(G0,P);j=G0['seam_index'];P0,M=morph(P,G0['mapping']);p,a=A[j]
  assert {M[p],M[a]}==set(flag) and set(M.values())&set(range(n0))==set(flag)
  F=set(M.values())-set(range(n0));assert not F&fresh;fresh|=F
  R=[Y|Z for Y,Z in zip(R,P0,strict=True)]
  U.extend(e(M[u],M[v])for i,(u,v)in enumerate(A)if i!=j)
 U.extend(V[2:])
 profiles(z,R,U,(0,0,0)+(1,)*(len(V)-2))
for z in raw['mirrored']:
 G=z['negative'];W=pp(G);V=neg(G,W);X=z['positive'];P=pp(X);U=pos(X,P)
 s=tuple(X['seam']);t=tuple(G['seam']);P0,M=morph(P,X['mapping']);assert {M[u]for u in s}==set(t) and set(M.values())&set(range(G['n']))==set(t)
 assert all(s[1-j] not in e0 for j,Y in enumerate(P)for e0 in Y)
 R=[Y|Z for Y,Z in zip(W,P0,strict=True)];B=[e(M[u],M[v])for u,v in U if (u,v)!=s]+[u for u in V if u!=t]
 profiles(z,R,B,(0,)*(len(U)-1)+(1,))
