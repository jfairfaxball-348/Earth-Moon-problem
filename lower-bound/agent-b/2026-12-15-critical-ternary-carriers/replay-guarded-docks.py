"""Replay both-page docks, exact flag modes and optional exact-nine certificate."""
from itertools import combinations
from pathlib import Path
import json,sys
import networkx as nx
from importlib import import_module
B=import_module('replay-critical-packet')
D=B.load('triangle-independent-dock-20.json');E,P=B.verify(D,20,98,9)
T=D['dock'];G=D['guards'];f=tuple(D['outputs'])
orig=set(map(tuple,B.load('critical-donor-17.json')['edges']))
assert set(T)==set(f)|{G[0]} and G==[17,18,19] and f in orig
assert set(e for e in E if max(e)<17)==orig-{f}
assert sorted(u for u,v in E if v>=17)==list(range(17))
assert not any(set(e)<=set(T)or set(e)<=set(G) for e in E)
assert len({D['word9'][v]for v in G})==1
assert len({D['word9'][v]for v in f})==1
def word(w,E,n,k):return len(w)==n and all(0<=c<k for c in w) and all(w[u]!=w[v]for u,v in E)
# The extra vertex is virtual. Its star certifies a common face for docking.
for j,p in enumerate(P):
 extra={(u,20)for u in T}
 A=nx.PlanarEmbedding();A.set_data(dict(enumerate(D['outer_star_rot'][j])));A.check_structure()
 assert {B.key(u,v)for u,v in A.edges}==p|extra
 assert nx.check_planarity(B.graph(range(21),p|extra))[0]
print('20/98: independent three-port dock verified on both planar pages')
ports=tuple(G)+f
atlas=B.load('projected-dock-source.json')[0]
assert tuple(atlas['ports'])==ports and atlas['dead']==['00012']
def partitions(n):
 if n==0:
  yield ()
 else:
  for z in partitions(n-1):
   for c in range(max(z,default=-1)+2):yield z+(c,)
intrinsic=[(i,j)for i,j in combinations(range(5),2)if B.key(ports[i],ports[j])in E]
allow={''.join(map(str,z))for z in partitions(5)if all(z[i]!=z[j]for i,j in intrinsic)}
assert len(allow)==27 and set(atlas['live'])==allow-{'00012'}
for s,w in atlas['live'].items():
 assert word(w,E,20,9) and s==''.join(str(w[v])for v in ports)
path=[17,10,2,18]
assert not set(path[1:-1])&set(ports)
assert all(B.key(u,v)in P[0]for u,v in zip(path,path[1:]))
assert all(s[0]==s[1] or s in atlas['live']for s in allow)
print('five ports: 26 literal extensions; sufficient-pair compression checked')

X=B.load('cyclic-flag-dock-37.json');F,Q=B.verify(X,37,196,9)
M=X['map_second'];assert len(set(M))==20 and set(range(20))&set(M)==set(T)
assert [M[v]for v in T]==T[1:]+T[:1]
assert X['guards']==[G,[M[v]for v in G]]
assert F==E|{B.key(M[u],M[v])for u,v in E}
for j,p in enumerate(P):assert Q[j]==p|{B.key(M[u],M[v])for u,v in p}
assert word(X['word8'],F,37,8)
def flags(Y,E):
 assert set(Y['flag_words'])=={'00','01','10'}
 for s,w in Y['flag_words'].items():
  assert word(w,E,37,9)
  assert s==''.join(str(int(len({w[v]for v in S})==1))for S in X['guards'])
flags(X,F)
# With both flags on, the two rotated output equalities contradict the
# fact the first output pair misses the first guard hue. At eight both
# output equalities always hold by criticality, regardless of flags.
S=set(T[:2]);U={M[v]for v in T[:2]}
assert len(S|U)==3 and len(S&U)==1 and T[2]in U
print('37/196: all three legal flag patterns, rank exactly eight')

name='rank9-minimal-flag-dock-37.json'
if (B.base/name).exists():
 Z=B.load(name);H,R=B.verify(Z,37,len(Z['edges']),9);flags(Z,H)
 assert F<=H
 A=list(map(tuple,Z['new_edges']))
 assert set(A)==H-F
 assert A==[B.key(T[0],T[2])] # at eight all three dock hues coincide
 assert all(word(w,H-{e},37,8)for e,w in zip(A,Z['word8_without_each'],strict=True))
 C=Z['clique8_cnf']
 assert len(C)==7 and set(combinations(C,2))<=F
 b=lambda u,c:1+8*u+c
 I=([[b(u,c)for c in range(8)]for u in range(37)]+
    [[-b(u,c),-b(v,c)]for u,v in sorted(H)for c in range(8)]+
    [[b(u,c)]for c,u in enumerate(C)]+
    [[-b(T[0],c),b(v,c)]for v in T[1:]for c in range(8)]+
    [[-b(v,c),b(T[0],c)]for v in T[1:]for c in range(8)])
 print(f'37/{len(H)}: rank exactly nine (dock chord), all three flag patterns replayed')
 if len(sys.argv)>1:
  q=Path(sys.argv[1]);q.write_text(f'p cnf 296 {len(I)}\n'+''.join(' '.join(map(str,l))+' 0\n'for l in I))
  print('Optional CNF includes the analytically forced dock equality clauses.')
